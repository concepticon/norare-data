def download(dataset):
    dataset.download_file(
        'https://www.polyu.edu.hk/lst/st-resources/Database/HK_RatingsNorm_2022.xlsx',
        'HK_RatingsNorm_2022.xlsx'
    )


def map(dataset, concepticon, mappings):
    dataset.extract_data(
        'HK_RatingsNorm_2022.xlsx',
        concepticon,
        mappings,
        gloss='CHINESE',
        language='zh'
    )
