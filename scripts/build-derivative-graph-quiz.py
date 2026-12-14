#!/usr/bin/env python3
"""Build the reviewed 2IEC derivative-graph quiz; never commit or deploy."""
import argparse
from fractions import Fraction
from html import escape
import json
import math
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent
QUIZ = ROOT / '2iec/Pure 1/Chapter 08 Differentiation/Match the Derivative Graph'
REVIEW = ROOT / 'Source Files/2iec/Pure 1/Chapter 08 Differentiation/Match the Derivative Graph'

def coefficients(values):
    values = [Fraction(str(v)) for v in values]
    while len(values)>1 and values[-1]==0: values.pop()
    return tuple(values)

def value(poly,x):
    answer=0
    for a in reversed(poly): answer=answer*x+float(Fraction(str(a)))
    return answer

def graph_description(poly, label):
    poly=coefficients(poly); degree=len(poly)-1
    if degree==0:
        return f'{label}. Horizontal line at y={float(poly[0]):g}, on equal-scale axes from -4 to 4.'
    kind={1:'Straight line',2:'Parabolic curve',3:'Cubic curve',4:'Quartic curve'}[degree]
    points=[]
    for x in range(-4,5):
        y=value(poly,x)
        if -4<=y<=4: points.append(f'({x}, {y:.2f}'.rstrip('0').rstrip('.')+')')
    return f'{label}. {kind} on equal-scale axes from -4 to 4. Visible reference points: '+', '.join(points)+'.'

def svg(poly,label,colour):
    lo,hi=-4,4; margin,side=36,288; unit=side/(hi-lo)
    assert unit==36
    px=lambda x:margin+(x-lo)*unit
    py=lambda y:margin+side-(y-lo)*unit
    desc=graph_description(poly,label)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" viewBox="0 0 360 360" role="img" aria-labelledby="title desc">',
       f'<title id="title">{escape(label)}</title><desc id="desc">{escape(desc)}</desc>',
       '<rect width="360" height="360" fill="white"/>',
       '<defs><clipPath id="plot"><rect x="36" y="36" width="288" height="288"/></clipPath></defs>']
    for k in range(-8,9):
        v=k/2
        stroke,width=('#b8cadb',1) if k%2==0 else ('#e0e9f1',.6)
        s += [f'<path d="M {px(v):g} 36 V 324 M 36 {py(v):g} H 324" fill="none" stroke="{stroke}" stroke-width="{width}"/>']
    s += ['<path d="M 36 180 H 324 M 180 36 V 324" fill="none" stroke="#475569" stroke-width="1.4"/>']
    for k in range(-4,5):
        if k:
            s += [f'<path d="M {px(k):g} 177.5 V 182.5 M 177.5 {py(k):g} H 182.5" stroke="#475569" stroke-width="1.2"/>']
    points=' '.join(f'{px(lo+i*(hi-lo)/600):.3f},{py(value(poly,lo+i*(hi-lo)/600)):.3f}' for i in range(601))
    s += [f'<polyline points="{points}" clip-path="url(#plot)" fill="none" stroke="{colour}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>']
    def label_at(x,y,text,centre=False):
        width=len(text)*9.2
        left=x-width/2 if centre else x
        return (f'<rect x="{left-1:g}" y="{y-13:g}" width="{width+2:g}" height="17" fill="white"/>'
                f'<text x="{x:g}" y="{y:g}" text-anchor="{"middle" if centre else "start"}">{text}</text>')
    s += ['<g fill="#334155" font-family="Arial, Helvetica, sans-serif" font-size="16">']
    for k in range(-4,5):
        if k:
            s += [label_at(px(k),196,str(k),True), label_at(185,py(k)+4,str(k))]
    s += [label_at(185,196,'0'), '</g>',
          '<g fill="#334155" font-family="Arial, Helvetica, sans-serif" font-size="14" font-style="italic"><text x="333" y="174">x</text><text x="167" y="25">y</text></g></svg>']
    return '\n'.join(s)+'\n'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--draft',type=Path,help='Import a reviewed question draft for the first build')
    parser.add_argument('--release',action='store_true',help='Remove the draft notice after teacher approval; does not commit or deploy')
    args=parser.parse_args()
    datafile=QUIZ/'quiz-data.json'
    source=args.draft or datafile
    data=json.loads(source.read_text())
    assert len(data['questions'])==20
    data['quiz'].update(title='Match the Derivative Graph',course='2IEC - Pure 1',
        topic='Chapter 8 - Differentiation',
        instructions='Match each blue original graph to one of the red derivative graphs A, B, C or D. Look for positive and negative gradients and horizontal tangents. Every graph has equal x and y unit scales. Dark grid lines mark 1 unit; light grid lines mark half a unit. The last two questions are extension.',
        source_reference='Original')
    if args.release:
        data['quiz'].pop('review_status',None)
    elif args.draft:
        data['quiz']['review_status']='Local draft - awaiting final teacher review before publication'
    diagrams=QUIZ/'diagrams';diagrams.mkdir(parents=True,exist_ok=True)
    for i,q in enumerate(data['questions'],1):
        g=q['graph_spec']; original=g['original_coefficients']; options=g['option_coefficients']
        derivative=coefficients([j*v for j,v in enumerate(coefficients(original))][1:] or [0])
        assert coefficients(options[q['answer']])==derivative,(i,'answer')
        assert sum(coefficients(p)==derivative for p in options)==1
        assert len(set(map(coefficients,options)))==4
        for key in ['x_range','original_y_range','options_y_range']:
            assert g[key]==[-4,4]
        assert g['unit_aspect_ratio']==1
        q['diagram']=dict(src=f'diagrams/q{i:02}-original.svg',
            alt=graph_description(original,f'Original graph for Question {i}'),
            title='Original graph',
            caption='Equal x/y scales. Dark square = 1 unit; light square = half a unit.')
        (QUIZ/q['diagram']['src']).write_text(svg(original,f'Original graph for Question {i}','#075985'))
        q['option_diagrams']=[]
        for j,p in enumerate(options):
            letter='ABCD'[j]; name=f'diagrams/q{i:02}-{letter.lower()}.svg'
            q['option_diagrams'].append(dict(src=name,alt=graph_description(p,f'Option {letter} for Question {i}')))
            (QUIZ/name).write_text(svg(p,f'Option {letter} for Question {i}','#dc2626'))
        reason=q.get('teacher_reason')
        if reason:
            reason=re.sub(r'\b[xy]=[\w+()^\-]+',lambda m:r'\('+m[0]+r'\)',reason)
            old=q['working']; algebra=old[old.index('<p>Algebraic check:'):]
            q['working']=f'<p>{reason}</p>'+algebra
        q['solution']=f'Graph {"ABCD"[q["answer"]]}.'
        for key in ['teacher_original','teacher_derivative','teacher_reason']: q.pop(key,None)
    datafile.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    subprocess.run(['python3',str(ROOT/'scripts/render-quiz.py'),str(datafile)],check=True)
    print(f'Built 20 reviewed questions and 100 square-grid SVG graphs at {QUIZ}')

if __name__=='__main__':main()
