"""Build the four animated SVGs for the profile. Dates use arXiv v1 months except for the LOOM-Eval November 2025 SparseAttn update."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
# Dates indicate chronological order, not elapsed distance or conference dates.
# The slash marks visual line breaks only. CaliDrop uses the title supplied by the author.
WORK = [
    ("May", "OTT", "ACL 2025", "Accurate KV Cache/Quantization with/Outlier Tokens Tracing", "2505.10938"),
    ("Jul", "CaliDrop", "arXiv", "Recovering Semantic/Loss in Extreme KV/Cache Compression via/Query-Based Calibration", "2507.19906"),
    ("Nov", "LOOM-Scope", "Core Contributor", "a comprehensive/and efficient/LOng-cOntext Model/evaluation framework", "2507.04723"),
    ("Jan", "Elastic Attention", "ICML 2026", "Test-time Adaptive/Sparsity Ratios for/Efficient Transformers", "2601.17367"),
    ("Apr", "Flux Attention", "NeurIPS 2026", "Context-Aware Hybrid/Attention for Efficient/LLMs Inference", "2604.07394"),
]
PHASES = ["Memory Efficiency", "Adaptive Attention", "Model–System–Hardware Co-design"]


def render(dark, mobile):
    bg, ink, muted, line, faint = (
        ("#101827", "#eff5ff", "#b5c5d8", "#344457", "#2c3d50")
        if dark else ("#ffffff", "#142443", "#425470", "#d4deea", "#dce5ee")
    )
    colors = (["#50d6bc", "#49c9e6", "#67bffa", "#81afff", "#ba9aff"] if dark else
              ["#00826a", "#007c99", "#136fa6", "#2867c6", "#6845c0"])
    w, h = (400, 1110) if mobile else (1120, 724)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, sans-serif">',
           '<title>Efficient LLM Inference</title>',
           '<desc>Research timeline. ' +
           ' '.join(f'{name}, {title.replace("/", " ")} (arXiv {key}).' for _,name,_,title,key in WORK) +
           ' Meta-Infer, Core Contributor, Model–System–Hardware Co-design.</desc>',
           f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="18" fill="{bg}" stroke="{line}"/>']

    # The original drawing is the fallback for reduced motion and static renderers.
    svg.append("""<style>
    @media (prefers-reduced-motion: no-preference) {
      .wave { animation: drift 5s ease-in-out var(--delay) infinite alternate; }
      .phase { animation: illuminate .85s ease-out var(--delay) backwards; }
      .data { animation: stream 6s linear var(--delay) infinite; stroke-dasharray: .13 1; }
      .cell { animation: process 6s ease-in-out var(--delay) infinite; }
      .line { stroke-dasharray: 1 1; animation: draw var(--time) linear var(--delay) backwards; }
      .node { transform-box: fill-box; transform-origin: center;
              animation: pulse 4.8s ease-out var(--delay) infinite; }
      .entry { animation: arrive .52s ease-out var(--delay) backwards; }
      .layer { animation: float 3.8s ease-in-out var(--delay) infinite; }
    }
    @keyframes drift { from {transform:translateY(-4px)} to {transform:translateY(5px)} }
    @keyframes illuminate { from {opacity:.36;transform:translateY(5px)} }
    @keyframes stream {
      0% {stroke-dashoffset:.14;opacity:0}
      2%,14% {opacity:1}
      17%,100% {stroke-dashoffset:-1;opacity:0}
    }
    @keyframes process {0%,19%,100% {opacity:1} 9% {opacity:.34}}
    @keyframes draw { from {stroke-dashoffset:1} to {stroke-dashoffset:0} }
    @keyframes pulse {0% {transform:scale(.55);opacity:.6}
      17%,100% {transform:scale(1.52);opacity:0}}
    @keyframes arrive {from {opacity:.32;transform:translateY(6px)}}
    @keyframes float {0%,100% {transform:translateY(0)} 50% {transform:translateY(-6px)}}
    </style>""")

    def group(effect,delay):
        svg.append(f'<g class="{effect}" style="--delay:{delay:.2f}s">')

    def trace(d,color,delay,duration):
        svg.append(f'<path d="{d}" pathLength="1" fill="none" stroke="{color}" stroke-width="2" class="line" style="--delay:{delay:.2f}s;--time:{duration}s"/>')

    def stream(d,delay):
        svg.append(f'<path class="data" d="{d}" fill="none" stroke="{"#ffffff" if not mobile or dark else "#132d67"}" stroke-width="3.5" stroke-linecap="round" pathLength="1" opacity="0" style="--delay:{delay:.2f}s"/>')

    def label(x, y, s, size, color=ink, weight=400, space=0, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" letter-spacing="{space}" text-anchor="{anchor}">{s}</text>')

    def path(d, color=line, width=1):
        svg.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')

    def tile(x, y, color, width=9, height=9, opacity=1):
        svg.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="2" fill="{color}" opacity="{opacity}"/>')

    def dot(x,y,c,r=4):
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    # The masthead and the lower timeline use two contrast palettes.
    top = ["#5ae8d1", "#79bbff", "#ccadff"]
    lower = "#191e35" if dark else "#f3f3fe"
    cap = 64 if mobile else 268
    svg.append(f"""<defs>
      <clipPath id="frame"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17"/></clipPath>
      <linearGradient id="sky" x2="1" y2=".22">
        <stop stop-color="#092c3b"/><stop offset=".49" stop-color="#102341"/><stop offset="1" stop-color="#241d48"/>
      </linearGradient>
      <linearGradient id="rail" gradientUnits="userSpaceOnUse" x1="115" x2="987">{"".join(f'<stop offset="{i*.25}" stop-color="{c}"/>' for i,c in enumerate(colors))}</linearGradient>
      <linearGradient id="wave" gradientUnits="userSpaceOnUse" x2="{51 if mobile else 308}">
        <stop stop-color="white"/><stop offset=".6" stop-color="white" stop-opacity=".8"/><stop offset="1" stop-color="white" stop-opacity="0"/>
      </linearGradient>
      <mask id="fade" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{cap}">
        <rect width="{w}" height="{cap}" fill="url(#wave)"/>
      </mask>
      <pattern id="grid" width="14" height="14" patternUnits="userSpaceOnUse">
        <circle cx="7" cy="7" r="1" fill="#d5e9ff" opacity=".13"/>
      </pattern>
      <radialGradient id="halo"><stop stop-color="white" stop-opacity=".10"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
    </defs><g clip-path="url(#frame)">
    <rect width="{w}" height="{cap}" fill="url(#sky)"/>
    <rect width="{w}" height="{cap}" fill="url(#grid)"/>""")
    # Fine contour lines flank the title without passing behind the letters.
    for side in (0,1):
        span = 51 if mobile else 308
        svg.append(f'<g transform="translate({w*side} 0) scale({1-2*side} 1)" opacity=".53" mask="url(#fade)">')
        for n in range(9 if mobile else 18):
            group("wave", -n*.24-side*2)
            y0 = 4+n*(7 if mobile else 5)
            y1 = (29 if mobile else 44)+n*.65
            path(f"M-4 {y0} C{span*.42} {y0+40} {span*.55} {y1-46+n*2} {span} {y1}",top[2*side],.8)
            svg.append("</g>")
        svg.append('</g>')
    if mobile:
        for y,hue,ht in [(64,colors[0],69),(549,colors[3],77),(887,colors[4],92)]:
            svg.append(f'<rect width="400" y="{y}" height="{ht}" fill="{hue}" opacity=".08"/>')
    else:
        svg.append(f'<rect width="{w}" y="572" height="155" fill="{lower}"/>')
    svg.append('</g>')

    def overview(i,x,y,scale=1):
        c = colors[(1,3,4)[i]] if mobile else top[i]
        svg.append(f'<g transform="translate({x} {y}) scale({scale}) translate(-108 -40)">')
        if not mobile:
            svg.append('<ellipse cx="108" cy="40" rx="153" ry="77" fill="url(#halo)"/>')
        group("phase",i*.42)
        if i==0:
            for col in range(6):
                group("cell",col*.07)
                for row in range(5):
                    tile(5+col*13,9+row*13,c,10,10,.95 if col in (0,4) else .32)
                svg.append("</g>")
            group("cell",1.06)
            for row in range(5):
                for col in range(3):
                    tile(164+col*13,9+row*13,c,10,10,.95 if col!=1 else .55)
            svg.append("</g>")
            for j in range(5):
                path(f'M86 {14+j*13} C114 {14+j*13} 111 {30+5*j} 134 {30+5*j}',c,1.8)
                stream(f'M86 {14+j*13} C114 {14+j*13} 111 {30+5*j} 134 {30+5*j} L152 40',.36+j*.05)
            path("M135 40 h17 l-6 -6 M152 40 l-6 6",c,2.5)
        elif i==1:
            for j in range(3):
                path(f'M17 {20+j*20} C40 {20+j*20} 36 40 60 40',c,2)
                dot(12,20+j*20,c,5)
                stream(f'M17 {20+j*20} C40 {20+j*20} 36 40 60 40',1.42+.07*j)
            path("M60 40 l18 -18 18 18 -18 18 Z",c,3)
            dot(78,40,c)
            for j in range(2):
                cy = 18+44*j
                path(f'M96 40 C119 40 116 {cy} 140 {cy} l-5 -5 M140 {cy} l-5 5',c,2)
                stream(f'M96 40 C119 40 116 {cy} 140 {cy}',2.18+j*.38)
                group("cell",2.7+.38*j)
                for k in range(6):
                    for r in range(3):
                        tile(151+10*k,cy-14+r*10,c if not j or k==0 or k>=5-r else (faint if mobile else "#354c6b"),8,8)
                svg.append("</g>")
        else:
            group("cell",3.4)
            for a in (0,1):
                for ya in ([27,53] if a==0 else [16,40,64]):
                    for yb in ([16,40,64] if a==0 else [27,53]):
                        path(f'M{6+22*a} {ya} L{28+22*a} {yb}',c,1.5)
            for j,ys in enumerate(([27,53],[16,40,64],[27,53])):
                for yy in ys:
                    dot(6+22*j,yy,c,5)
            svg.append("</g>")
            for dx in (61,136):
                path(f'M{dx} 35 h18 l-4 -4 M{dx+18} 45 h-18 l4 4',c,2)
                stream(f'M{dx} 35 h18',3.68 if dx==61 else 4.28)
            group("cell",4.05)
            for yy in (16,34,52):
                tile(87,yy,c,42,13,.9)
                dot(94,yy+6.5,bg if mobile else "#241d48",2)
                path(f'M114 {yy+6.5} h9',bg if mobile else '#241d48',1.5)
            svg.append("</g>")
            group("cell",4.75)
            for j in range(4):
                v = 174+10*j
                path(f'M{v} 19 v-6 M{v} 61 v6 M168 {25+10*j} h-6 M210 {25+10*j} h6',c,2.5)
            path('M168 19 h42 v42 h-42 Z',c,3)
            for a in range(3):
                for b in range(3):
                    tile(175+10*a,26+10*b,c,8,8,.6 if a!=b else 1)
            svg.append("</g>")
        svg.append("</g></g>")

    label(w/2, 41 if mobile else 61, "Efficient LLM Inference",
          25 if mobile else 41, "#f5fbff", 700, -1, "middle")
    if mobile:
        for i,(date,y) in enumerate(zip(("2025","2026","Present"),(96,586,928))):
            label(48,y-10,date,15,colors[(1,3,4)[i]],700)
            overview(i,323,y,.52)
            if i==2:
                label(48,y+15,"Model–System–Hardware",18,ink,700,-.45)
                label(48,y+37,"Co-design",18,ink,700,-.45)
            else:
                label(48,y+18,PHASES[i],21,ink,700,-.5)

        points = [(23,y) for y in (158,288,429,648,777,1007)]
    else:
        for i,(x,date) in enumerate(zip((163,504,891),("2025","2026","Present"))):
            label(x,103,date,18,top[i],700,1.3,"middle")
            overview(i,x,158)
            label(x,236,PHASES[i],24,"#f3f8ff",700,-.55,"middle")
        for x in (298,651):
            path(f'M{x} 158 h70 l-7 -7 M{x+70} 158 l-7 7','#91aacc',1.7)

        points = [(115+218*i,311) for i in range(5)]
        trace("M115 311 H987","url(#rail)",.52,2.48)
        trace("M987 311 H1074 Q1099 311 1099 336 V618 Q1099 643 1074 643 H1045",colors[-1],3,1.02)
        path("M1092 566 l7 7 7 -7",colors[-1],2.5)
    for i, ((x,y),(u,v)) in enumerate(zip(points,points[1:])):
        if mobile:
            trace(f'M{x} {y} L{u} {v}',colors[i],.52+.62*i,.62)
        else:
            for t in (2,4,6,8):
                path(f'M{x+t*21.8} {y-4} v8',colors[i],1)

    def marker(x,y,c,delay):
        svg.append(f'<circle class="node" cx="{x}" cy="{y}" r="15" fill="none" stroke="{c}" stroke-width="2" opacity="0" style="--delay:{delay:.2f}s"/>')
        svg.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}" opacity=".11"/>')
        for r,fill in [(9,c),(6.5,bg),(4,c)]:
            dot(x,y,fill,r)

    def tag(x,y,width,c):
        svg.append(f'<rect x="{x-width/2}" y="{y-22}" width="{width}" height="32" rx="8" fill="{c}" opacity="{.15 if dark else .085}"/>')

    for i,(month,name,venue,title,key) in enumerate(WORK):
        c = colors[i]
        x,y = points[i]
        marker(x,y,c,.52+.62*i)
        group("entry",.42+.62*i)
        if mobile:
            label(48,y+5,month.upper(),14,c,700,1)
            label(100,y+5,venue,14,muted,600)
            label(48,y+36,name,22,ink,700,-.5)
            line_no, row = 0, ""
            for word in title.replace("/"," ").split():
                if len(row)+len(word)>37:
                    label(48,y+62+line_no*21,row,16,muted)
                    row = ""
                    line_no += 1
                row = (row+" "+word).strip()
            label(48,y+62+line_no*21,row,16,muted)
        else:
            label(x,351,f"{month.upper()} {2025+int(i>=3)}",17,c,700,1,"middle")
            label(x,390,name,25,ink,700,-.6,"middle")
            for n,part in enumerate(title.split("/")):
                label(x,423+n*24,part,18,muted,anchor="middle")
            tag(x,538,[108,74,174,120,152][i],c)
            label(x,538,venue,17,c,700,.3,"middle")
        svg.append("</g>")
    accent = colors[-1]
    if mobile:
        marker(*points[-1],accent,3.62)
        group("entry",3.52)
        label(48,1012,"NOW",14,accent,700,1)
        label(100,1012,"Core Contributor",14,muted,600)
        label(48,1043,"Meta-Infer",22,ink,700,-.5)
        label(48,1071,"Long-context LLM inference engine",16,muted)
    else:
        group("entry",3.62)
        # Exploded isometric stack at the endpoint of the timeline.
        svg.append('<g transform="translate(991 644)">')
        for j in (1,0,-1):
            svg.append(f'<g transform="translate(0 {j*18})">')
            group("layer",-.55*j)
            c = [colors[4],colors[3],colors[1]][j+1]
            svg.append(f'<path d="M-51 0 L0 26 51 0 v6 L0 32 -51 6 Z" fill="{c}" opacity=".75"/>')
            svg.append(f'<path d="M-51 0 L0 -26 51 0 0 26 Z" fill="{lower}" stroke="{c}" stroke-width="2"/>')
            if j == -1:
                svg.append('<g transform="matrix(1 .51 -1 .51 0 -18)">')
                for a in range(4):
                    for b in range(4):
                        tile(a*9,b*9,c,7,7,.95 if a==b else .48)
                svg.append('</g>')
            svg.append('</g></g>')
        svg.append('</g>')
        dot(49,631,accent,5)
        label(64,637,"NOW",17,accent,700,1.4)
        label(131,637,PHASES[-1],28,ink,700,-.65)
        label(131,672,"Long-context LLM inference engine",20,muted)
        path("M687 611 V685")
        label(732,637,"Meta-Infer",30,ink,700,-.5)
        label(732,672,"Core Contributor",19,accent,700)
    svg.append('</g></svg>')
    file = 'research-' + ('mobile-' if mobile else '') + ('dark' if dark else 'light') + '.svg'
    content = '\n'.join(svg)+'\n'
    (OUT / file).write_text(content, encoding='utf-8')
    # Embedded SVGs may not inherit the document's motion preference.
    still = content[:content.index('<style>')] + content[content.index('</style>')+8:]
    (OUT / ('still-' + file)).write_text(still, encoding='utf-8')


if __name__ == '__main__':
    for theme in (False, True):
        for narrow in (False, True):
            render(theme, narrow)
