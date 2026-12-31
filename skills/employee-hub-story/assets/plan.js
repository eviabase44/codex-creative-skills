// Avoid rewriting numbers or interpreting an author's position on an open question.
function storyParts(text) {
  const lines = text.trim().split(/\n+/).map((s) => s.trim()).filter(Boolean);
  const options = [], intro = [], names = new Map();
  for (const line of lines) {
    const option = line.match(/^([A-D])[.)]\s+(.+)/);
    if (option) options.push({ letter: option[1], text: option[2] });
    else if (/^Key\s*:/i.test(line)) {
      for (const pair of line.slice(line.indexOf(":") + 1).split(/[·|]/)) {
        const match = pair.trim().match(/^([A-D])\s*=\s*(.{1,50})$/);
        if (match) names.set(match[1], match[2]);
      }
    } else intro.push(line);
  }
  const compare = options.length >= 2 && options.length <= 4 &&
    options.every((o, i) => o.letter === "ABCD"[i]);
  return {
    lines: compare ? intro : lines,
    options: compare ? options : [],
    key: compare && options.every((o) => names.has(o.letter))
      ? options.map((o) => ({ letter: o.letter, text: names.get(o.letter) }))
      : [],
  };
}

// Editorial routing, not a feed score. Always allow a different format.
function recommend(story, platform) {
  const { options, lines } = storyParts(story), x = platform === "x";
  if (options.length) {
    return x
      ? {
        format: "image",
        reason:
          "Keep every option in one image so readers can compare them without leaving the post.",
      }
      : {
        format: "carousel",
        reason:
          "Give each version a page so readers can compare them at their own pace.",
      };
  }
  if (
    /\b(?:loop(?:ing)?|toggle[ds]?|before (?:and|vs\.?|\/) after|blink(?:s|ing)?|repeats?)\b/i
      .test(story)
  ) {
    return {
      format: "gif",
      reason:
        "A repeated change makes sense on a short loop. Keep the labels visible without playback.",
    };
  }
  if (
    /\b(?:walkthrough|screen recording|watch how|demo(?:nstration)?|step by step|in motion|timelapse|time-lapse)\b/i
      .test(story)
  ) {
    return {
      format: "video",
      reason:
        "The order matters here. Show the steps in sequence with captions that work without sound.",
    };
  }
  const steps = lines.length > 2 ||
    (story.match(/[.!?]\s+/g) || []).length >= 2 ||
    /\b(?:first|then|finally|lessons|steps|versions|alternatives|variations)\b/i
      .test(story);
  if (steps && !x) {
    return {
      format: "carousel",
      reason:
        "Let people move through the setup, the decision and the outcome one page at a time.",
    };
  }
  if (x && steps && story.length > 340 && paragraphs(lines).length <= 4) {
    return {
      format: "carousel",
      reason:
        "Use a small set of images so the details stay large enough to read on X.",
    };
  }
  return {
    format: "image",
    reason: x
      ? "Keep the main point and its context together in one image on X."
      : "The central idea reads in a single frame. Keep the supporting detail in the post.",
  };
}

function picture(text) {
  const motifs = [
    ["lamp", /\blamps?\b|מנורה/i],
    [
      "voice",
      /\b(?:speak|voice|spoken|interview|sound|podcast|audio|conversation|aloud)\b/i,
    ],
    [
      "time",
      /\b(?:hours?|minutes?|days?|time|clock|morning|midnight|deadline)\b/i,
    ],
    [
      "path",
      /\b(?:route|road|path|way|journey|went|arrived|trip|cycle|cyclist)\b/i,
    ],
    [
      "screen",
      /\b(?:app|ui|screen|product|website|demo|software|code|built|click)\b/i,
    ],
    [
      "pen",
      /\b(?:wrote|draft|story|words?|line|article|copy|write|writing|message)\b/i,
    ],
  ];
  return motifs.find(([, regex]) => regex.test(text))?.[0] || "type";
}

function paragraphs(lines) {
  // Respect line breaks. Split prose on complete sentence boundaries if possible.
  const segmenter = new Intl.Segmenter(undefined, { granularity: "sentence" });
  return lines.flatMap((line) =>
    Array.from(segmenter.segment(line), (s) => s.segment.trim())
  ).filter(Boolean);
}

function planStory(story, platform) {
  const { lines, options, key } = storyParts(story);
  const { format, reason } = recommend(story, platform);
  const motif = picture(story);
  const pages = [];
  if (options.length) {
    const title = lines[0] || "Which one would you choose?";
    const note = lines.slice(1).join(" ");
    pages.push({ kind: "cover", title, note, motif });
    const context = /\bfictional\b/i.test(story) ? "FICTIONAL" : "";
    for (const opt of options) {
      pages.push({ kind: "option", context, ...opt, title: opt.text, motif });
    }
    if (key.length) {
      pages.push({ kind: "key", title: "Which did you pick?", key, motif });
    }
  } else {
    const beats = paragraphs(lines);
    for (const phrase of beats) {
      const local = picture(phrase);
      pages.push({
        kind: "beat",
        title: phrase,
        motif: local === "type" ? motif : local,
      });
    }
  }
  const first = pages[0] || { kind: "beat", title: "", motif };
  const poster = options.length
    ? {
      kind: "comparison",
      context: pages[1].context,
      title: first.title,
      motif,
      options,
    }
    : { ...first, note: pages.length > 1 ? pages.at(-1).title : "" };
  const count = (s) => s.trim().split(/\s+/).filter(Boolean).length;
  const durations = pages.map((p) =>
    Math.max(
      3,
      (count(p.title) + count(p.note || "") +
            (p.key || []).reduce((a, k) => a + 1 + count(k.text), 0)) / 4 + 1,
    )
  );
  const hold = Math.max(
    7,
    ...durations.filter((_, i) => pages[i].kind === "option"),
  );
  pages.forEach((p, i) => {
    if (p.kind === "option") durations[i] = hold;
  });
  if (key.length) {
    durations[durations.length - 1] = Math.max(5, durations.at(-1));
  }
  return { pages, poster, durations, format, reason };
}
