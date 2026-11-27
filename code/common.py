"""Shared configuration. Run every script from any directory."""
from pathlib import Path
import json
import hashlib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AS_OF = '2026-11-26'
SOURCES = {
    'boxoffice': {
        'source_key': 1, 'dataset': 'ashenp/tmdb-box-office-dataset-for-prediction',
        'file': 'dataset_1_collected_data.csv', 'uploaded_at': '2025-05-11',
        'mature_release_cutoff': '2023-12-31',
    },
    'metadata': {
        'source_key': 2, 'dataset': 'tmdb/tmdb-movie-metadata',
        'file': 'tmdb_5000_movies.csv', 'uploaded_at': '2017-09-28',
        'mature_release_cutoff': '2015-12-31',
    },
}
LISTS = ['genres', 'production_companies', 'production_countries', 'cast', 'directors']
NUMBERS = ['budget', 'revenue', 'runtime', 'vote_average', 'vote_count', 'popularity']

def save_csv(df, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding='utf-8-sig')

def save_json(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=str), encoding='utf-8')

def read_clean():
    d = pd.read_csv(ROOT / 'data/clean/movies_clean.csv')
    for col in LISTS:
        d[col] = d[col].fillna('[]').map(json.loads)
    d['release_date'] = pd.to_datetime(d.release_date, errors='coerce')
    return d

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()
