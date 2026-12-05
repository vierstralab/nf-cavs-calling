import pandas as pd
import argparse
from cavs_calling.aggregation import starting_columns


def main(new_df, old_df):
    if new_df is None or new_df.empty:
        return old_df
    group_cols = [*starting_columns, 'sample_id']
    initial_columns = old_df.columns
    old_df = old_df.set_index(group_cols)
    new_df = new_df.set_index(group_cols)
    assert len(new_df.index.difference(old_df.index)) == 0
    old_df.loc[new_df.index] = new_df
    return old_df.reset_index()[initial_columns]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Merge results of two BADmaps calling iterations')
    parser.add_argument('-n', help='New BAD intersection file', default=None)
    parser.add_argument('-o', help='Old BAD intersection file')
    parser.add_argument('--output', help='Output file name')
    args = parser.parse_args()
    old_df = pd.read_table(args.o, low_memory=False)
    new_df = None if args.n is None else pd.read_table(args.n, low_memory=False)
    main(new_df, old_df).to_csv(args.output, sep='\t', index=False)
