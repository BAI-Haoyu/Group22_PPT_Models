"""Predict new JSON scenarios without retraining. Use only trusted joblib files."""
import argparse
import json
from pathlib import Path
import joblib
import pandas as pd
from common import ROOT, save_csv
from course_features import INPUT_COLUMNS
from course_pipeline import restore

def predict(path, output):
    cases = pd.DataFrame(json.loads(Path(path).read_text(encoding='utf-8-sig')))
    missing = set(INPUT_COLUMNS)-set(cases.columns)
    if missing:
        raise ValueError('Missing fields: '+', '.join(sorted(missing)))
    cases['release_date'] = pd.to_datetime(cases.release_date, errors='raise')
    if cases.release_date.isna().any():
        raise ValueError('Every scenario needs an assumed release date.')
    result = cases[[c for c in ['scenario','title','budget','runtime','release_date'] if c in cases]].copy()
    for task in ['revenue','rating']:
        bundle = joblib.load(ROOT/f'models/{task}_model.joblib')
        result[task+'_prediction'] = restore(bundle['model'].predict(cases[INPUT_COLUMNS]),task)
        result[task+'_model'] = bundle['model_name']
    result['warning'] = 'Conditional estimate only; no guaranteed 2026 prediction interval.'
    save_csv(result,output)
    print(result.to_string(index=False))
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--input',default=str(ROOT/'config/avengers_scenarios.json'))
    parser.add_argument('--output',default=str(ROOT/'models/new_scenario_predictions.csv'))
    args=parser.parse_args()
    predict(args.input,args.output)
