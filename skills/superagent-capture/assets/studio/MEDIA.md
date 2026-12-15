# Preparing a private project

Run the skill's new-project.py with a brief or --example. Work in that copy, outside the public checkout. Install the Python dependencies from requirements.txt. Provide FFmpeg, FFprobe, Node.js, Playwright and Chrome. Use the environment variables SUPERAGENT_FONT and SUPERAGENT_BOLD_FONT for licensed Arial-compatible files when the system fonts are missing.

    python3 scripts/prepare-media.py --source /path/to/authorized-film.mp4 --opening /path/to/clean-welcome.png --portrait /path/to/mobile-master.mp4
    python3 scripts/server.py 4187

Use the authorized 960 × 540, 24 fps edition of the [public Superagent film](https://www.youtube.com/watch?v=nzx7rbeZqMQ) matching library.json. The preparation helper verifies its SHA-256 before using the saved frame coordinates. It derives the frame sequence, posters, stills and silent landscape ending locally. A different encode requires remeasurement and new source evidence.

Supply a clean welcome screenshot at 1206 × 2622 with the expected geometry. Review all persistent pixels, including account details, before sharing. The portrait ending is an edited 103-frame master. Supply the matching licensed master for mobile reflow. It is optional for desktop or explicitly requested legacy-fit projects. The validator checks the expected digest and frame regions. If you have no master, report that limitation. Do not label a scaled landscape export as the clean mobile version.

No source video, extracted screenshots, proprietary fonts or soundtrack are distributed with this package. Test any campaign output with your own inputs and permissions.
