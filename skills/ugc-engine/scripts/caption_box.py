"""Geist caption box: center visible glyphs, with equal safe inner padding.

Pillow is the only dependency. The caller owns timing and frame placement.
"""
from PIL import Image, ImageDraw, ImageFont

def caption_box(text, font_path, frame_width=720, font_px=None):
    scale=frame_width/720
    size=font_px or round(38*scale)
    font=ImageFont.truetype(str(font_path),size)
    pad=max(1,round(20*scale));gap=max(1,round(12*scale))
    safe=max(1,round(40*scale));radius=max(1,round(7*scale))
    lines=text.splitlines()
    if not 1<=len(lines)<=2 or any(not line.strip() for line in lines):
        raise ValueError('Use one or two nonempty caption lines.')
    glyphs=[]
    for line in lines:
        bbox=font.getbbox(line)
        mask=Image.new('L',(bbox[2]-bbox[0]+8,bbox[3]-bbox[1]+8),0)
        ImageDraw.Draw(mask).text((4-bbox[0],4-bbox[1]),line,font=font,fill=255)
        ink=mask.getbbox()
        if not ink:raise ValueError('Caption must contain visible text.')
        glyphs.append(mask.crop(ink))
    ink_width=max(im.width for im in glyphs)
    ink_height=sum(im.height for im in glyphs)+gap*(len(glyphs)-1)
    width=ink_width+2*pad;height=ink_height+2*pad
    if width>frame_width-2*safe:
        raise ValueError('Caption exceeds safe width; rewrap or shorten the cue.')
    text_mask=Image.new('L',(width,height),0)
    y=pad
    for im in glyphs:
        text_mask.paste(im,((width-im.width)//2,y));y+=im.height+gap
    result=Image.new('RGBA',(width,height),(0,0,0,0))
    ImageDraw.Draw(result).rounded_rectangle((0,0,width-1,height-1),radius=radius,fill=(0,0,0,190))
    white=Image.new('RGBA',(width,height),(255,255,255,255))
    result=Image.composite(white,result,text_mask)
    box=text_mask.getbbox();left,top,right,bottom=box
    margins={'left':left,'right':width-right,'top':top,'bottom':height-bottom}
    assert min(margins.values())>=pad
    assert abs(margins['top']-margins['bottom'])<=1
    assert abs(margins['left']-margins['right'])<=1
    return result,{'font':font.getname(),'font_px':size,'box_size':[width,height],'glyph_bounds':list(box),'inner_margins':margins,'padding_px':pad,'line_gap_px':gap,'minimum_frame_side_margin_px':safe}

def caption_position(box_size, frame_size=(720,1280), center_x=None, bottom=None, safe_px=None):
    fw,fh=frame_size;scale=fw/720
    cx=fw/2 if center_x is None else center_x
    end=fh-round(200*scale) if bottom is None else bottom
    safe=round(40*scale) if safe_px is None else safe_px
    bw,bh=box_size;x=round(cx-bw/2);y=round(end-bh)
    if min(x,y,fw-x-bw,fh-y-bh)<safe:
        raise ValueError('Dark caption box violates the frame safe area.')
    return x,y
