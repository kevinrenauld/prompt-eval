import json
import argparse

def evaluate(case):
    try:
        result = json.loads(case['response'])
    except (ValueError, TypeError):
        return False
    return isinstance(result, dict) and all(result.get(k) == v for k, v in case['expected'].items())

def main():
    parser = argparse.ArgumentParser(description='Evaluate saved model responses against expected JSON fields')
    parser.add_argument('file', nargs='?', default='cases.json')
    args = parser.parse_args()
    with open(args.file, encoding='utf-8') as f:
        cases = json.load(f)
    scores = [evaluate(c) for c in cases]
    for c, score in zip(cases, scores):
        print(c['name'], 'PASS' if score else 'FAIL')
    print(f'Passed {sum(scores)}/{len(scores)}')

if __name__ == '__main__':
    main()
