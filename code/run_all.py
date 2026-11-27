"""Run the frozen course protocol; use --with-talent for the earlier roster request.
All outputs in this project are replaceable. Run in an extracted working copy.
"""
import argparse,os
from pathlib import Path
from tempfile import TemporaryDirectory

def run():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--with-talent',action='store_true');args=ap.parse_args()
    with TemporaryDirectory() as cache:
        os.environ.setdefault('MPLCONFIGDIR',cache)
        for x in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ.setdefault(x,'1')
        import course_pipeline,ppt_evidence,verify_course_update
        course_pipeline.run();ppt_evidence.run();verify_course_update.run()
        if args.with_talent:
            import talent_experiment,verify_talent_experiment
            talent_experiment.train();verify_talent_experiment.run()
    print('Done. Presentation estimates: reports/forecast_decision_trace.csv. Optional experiment: talent_extension/.')
if __name__=='__main__':run()
