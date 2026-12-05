import pandas as pd
import argparse

from cavs_calling.pvalues import calc_pvalues


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Calculate per-sample allelic imbalance p-values')
    parser.add_argument('-I', help='BABACHI annotated BED file with SNPs')
    parser.add_argument('-O', help='File to save calculated p-value into')
    parser.add_argument('--coverage_threshold', type=int, help="""Coverage threshold for variants to calculate per-sample q-values.
                        Expected to be a positive integer""", default=15)
    args = parser.parse_args()
    input_df = pd.read_table(args.I, low_memory=False)
    modified_df = calc_pvalues(
        input_df,
        coverage_tr=args.coverage_threshold
    )
    modified_df.to_csv(args.O, sep='\t', index=None)
