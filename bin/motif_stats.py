#!/bin/which python3
import argparse
import pandas as pd

from cavs_calling.motif_enrichment import MotifEnrichment, merge_motif_hits


def main(variants_df, motifs_df, flank_width=20, fdr=0.1):
    variants_df = variants_df[variants_df['min_fdr'].notna()]
    motifs_df = motifs_df.rename(columns={'motif': 'motif_id'})
    print('Adding fields')
    data_df = merge_motif_hits(variants_df, motifs_df)
    data_df['imbalanced'] = data_df['min_fdr'] <= fdr

    data_df['power'] = data_df.eval('mean_cover * nSNPs')

    me = MotifEnrichment(flank_width=flank_width, n_shuffles=1000)
    return me.get_motif_stats(data_df)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Enrichment of CAVs inside motifs vs. flanks, per motif and group')
    parser.add_argument('variants', help='Path to file with CAVs significance')
    parser.add_argument('motifs', help='Path to file with motif hits at variants')
    parser.add_argument('outpath', help='Path to output file')
    parser.add_argument('--flank_width', help='Width of flanks', type=int, default=20)
    parser.add_argument('--fdr', help='FDR threshold for CAVs', type=float, default=0.1)
    args = parser.parse_args()

    print('Reading variants df')
    variants_df = pd.read_table(args.variants)
    print('Reading motifs df')
    motifs_df = pd.read_table(args.motifs)

    main(variants_df, motifs_df, flank_width=args.flank_width, fdr=args.fdr).to_csv(args.outpath, index=False, sep='\t')

