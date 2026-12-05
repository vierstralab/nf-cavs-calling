import argparse
import pandas as pd

from cavs_calling.aggregation import aggregate_variants


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Aggregate per-sample p-values and effect sizes by variant')
    parser.add_argument('-I', help='Per-sample p-values (calc_pval_binom.py output)')
    parser.add_argument('-O', help='File to save aggregated variants into')
    parser.add_argument('--chrom', help='Chromosome (for parallel execution)', default=None)
    parser.add_argument('--max_coverage_tr', type=int, help="""Threshold for the highest coverage of the variants aggregated at the same genomic position.
    Expected to be a positive integer""", default=15)
    args = parser.parse_args()

    pval_df = pd.read_table(args.I, low_memory=False)
    aggregate_variants(pval_df, args.max_coverage_tr, args.chrom).to_csv(args.O, sep='\t', index=False)
