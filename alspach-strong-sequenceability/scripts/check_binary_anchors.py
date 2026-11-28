"""Verify anchored difference matchings used to order binary sets through size 62 or 64."""
import argparse
import json
import subprocess
from itertools import combinations
from pathlib import Path


def three_spaces():
    result = set()
    for a,b,c in combinations(range(1,32),3):
        if a^b != c:
            result.add(sum(1<<u for u in (a,b,c,a^b,a^c,b^c,a^b^c)))
    if len(result)!=155:
        raise ValueError('expected 155 three-dimensional linear subspaces')
    return result


def support_coordinates(support):
    vertices = set(support)
    domain = [0]
    while not vertices.issubset(domain):
        v = max(sorted(vertices-set(domain)), key=lambda x:sum((y^x) in vertices for y in domain))
        domain += [v^y for y in domain]
    return domain


def support_maps(support, domain):
    """Up to 128 actual automorphisms suffice to omit already-covered images."""
    vertices = set(support)
    positions = [domain.index(v) for v in support]
    result = []

    def extend(image):
        size = len(image)
        if size == len(domain):
            images = [image[i] for i in positions]
            if set(images)!=vertices:
                raise ValueError('map does not preserve the support')
            result.append(tuple(1<<v for v in images))
            return
        required = [v in vertices for v in domain[size:2*size]]
        for v in support:
            if v in image:
                continue
            next_layer = [v^y for y in image]
            if all((y in vertices)==r for y,r in zip(next_layer,required)):
                extend(image+next_layer)
                if len(result)>=128:
                    break

    extend([0])
    return result


def profiles(records,n,min_rank=0,max_in_three=None,distinct=False):
    flats = three_spaces() if max_in_three is not None else []
    for k in range((n+1)//2,n+1):
        if distinct and k!=n:
            continue
        for support,*_ in records[k][0]:
            domain = support_coordinates(support)
            if len(domain)<1<<min_rank:
                continue
            mask = sum(1<<v for v in support)
            caps = [(flat,max_in_three-(mask&flat).bit_count()) for flat in flats]
            maps = support_maps(support,domain) if 0<n-k<k else []
            seen = set()
            for ix in combinations(range(k),n-k):
                doubled = [support[i] for i in ix]
                double_mask = sum(1<<v for v in doubled)
                if double_mask in seen:
                    continue
                if any((flat&double_mask).bit_count()>cap for flat,cap in caps):
                    continue
                for image in maps:
                    seen.add(sum(image[i] for i in ix))
                yield [*support,*doubled]


def check(binary,records,mode,description,n,**constraints):
    cases = [' '.join(map(str,case)) for case in profiles(records,n,**constraints)]
    run = subprocess.run([str(binary),mode],input='\n'.join(cases)+'\n',text=True,
                         capture_output=True,check=False)
    if run.returncode or not cases or not run.stdout.startswith(f'{len(cases)} profiles,'):
        raise SystemExit(f'{description} failed\n{run.stderr}{run.stdout}')
    print(f'PASS {description}: {run.stdout.strip()}',flush=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--binary',type=Path,required=True)
    parser.add_argument('--through',type=int,choices=[62,64],default=62)
    parser.add_argument('--certificate',type=Path,default=Path(__file__).resolve().parents[1]/'certificates'/'binary_five.json')
    args = parser.parse_args()
    records = json.loads(args.certificate.read_text(encoding='utf-8'))
    sizes = [len(records[k][0]) for k in range(6,16)]
    if sizes!=[9,14,21,34,50,67,91,113,129,145]:
        raise ValueError('unexpected five-dimensional support orbit counts')
    binary = args.binary.resolve()
    check(binary,records,'ordinary13','13 differences, seven holes',13)
    check(binary,records,'ordinary14','14 differences, seven holes',14,max_in_three=10)
    if args.through==64:
        check(binary,records,'double7','15 distinct differences, seven holes',15,distinct=True)
        check(binary,records,'double7','15 rank-five differences, seven holes',15,min_rank=5,max_in_three=10)
        check(binary,records,'double8','15 rank-five differences, eight holes',15,min_rank=5,max_in_three=9)
    print(f'PASS anchored matching tests through binary set size {args.through}.')
