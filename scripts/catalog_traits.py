"""Normalize equivalent visible-feature labels; never infer compatibility."""
from __future__ import annotations


def normalize_traits(raw):
    result={key:[] for key in ('slot','form','shell','colors','storage','markings','switch')}
    def add(key,value):
        if value not in result[key]:result[key].append(value)
    for key,values in raw.items():
        for value in values:
            lower=value.lower()
            if key=='slot':
                if 'slot-2' in lower or 'slot2' in lower:add(key,'GBA / DS Slot-2')
                elif 'slot-1' in lower:add(key,'Nintendo DS Slot-1')
                elif '3ds' in lower:add(key,'Nintendo 3DS cartridge slot')
                elif 'gb/gbc' in lower:add(key,'GB/GBC cartridge slot')
                else:add(key,value)
            elif key=='form':
                if 'full-height and short' in lower:
                    add(key,'Full-height GBA cartridge');add(key,'DS Lite-size Slot-2 cartridge')
                elif 'ds lite' in lower or 'ds-lite' in lower:add(key,'DS Lite-size Slot-2 cartridge')
                elif 'gba' in lower:add(key,'Full-height GBA cartridge')
                elif '3ds' in lower:add(key,'Nintendo 3DS cartridge')
                elif 'game boy' in lower:add(key,'GB/GBC cartridge')
                else:add(key,value)
            elif key=='shell':
                if 'opaque' in lower or 'interchangeable black' in lower:add(key,'Opaque')
                elif 'translucent' in lower or 'transparent' in lower:add(key,'Transparent / translucent')
                else:add(key,value)
            elif key=='colors':
                found=False
                for token,label in [('white','White'),('cream','Cream'),('black','Black'),('blue','Blue'),('navy','Blue'),('pink','Pink'),('purple','Purple'),('gray','Gray'),('grey','Gray'),('smoke','Gray'),('green','Green'),('red','Red'),('amber','Amber / orange'),('orange','Amber / orange'),('clear','Clear')]:
                    if token in lower:add(key,label);found=True
                if not found:add(key,value)
            elif key=='storage':
                if 'microsd' in lower:add(key,'microSD')
                elif 'minisd' in lower:add(key,'miniSD')
                elif 'fixed' in lower or 'no removable' in lower:add(key,'No memory-card slot')
                else:add(key,value)
            elif key=='switch':
                add(key,{'mode-a-b':'A/B mode switch','reset button':'Cartridge reset button','none':'No physical switch documented'}.get(lower,value))
            else:add(key,value)
    return result
