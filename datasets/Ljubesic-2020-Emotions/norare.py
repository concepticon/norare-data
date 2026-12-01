def download(dataset):
    dataset.download_zip(
        'https://www.clarin.si/repository/xmlui/bitstream/handle/11356/1318/LiLaH-HR-NL-SL.zip?sequence=6&isAllowed=y',
        'LiLaH-HR-NL-SL.zip',
        'LiLaH-HR-NL-SL/LiLaH-HR-NL-SL.tsv',
    )

def map(dataset, concepticon, mappings):
    def typify(row):
        return {k: True if v == '1' else (False if v == '0' else v) for k, v in row.items()}
    dataset.extract_data(
        [typify(r) for r in dataset.get_csv('LiLaH-HR-NL-SL/LiLaH-HR-NL-SL.tsv', delimiter="\t", dicts=True)],
        concepticon,
        mappings,
        gloss='DUTCH',
        language='nl'
    )    
