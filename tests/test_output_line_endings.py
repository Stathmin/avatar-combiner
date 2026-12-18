"""CFX-facing text outputs use CRLF on every platform."""

import shutil
from pathlib import Path

import run_pipeline

WORKBOOK = Path(__file__).resolve().parents[1] / 'src' / 'планшеты соя пробелы.xlsx'


def test_cfx_text_outputs_use_crlf_and_keep_blank_wells(tmp_path):
    shutil.copy(WORKBOOK, tmp_path / 'plates.xlsx')
    result = run_pipeline.run(base_dir=tmp_path, log=lambda message: None)

    for name in (
        'plate1_column.txt',
        'plate2_column.txt',
        'plate3_column.txt',
        'plate4_column.txt',
        'combined_384_plate_ids.txt',
    ):
        data = (result / name).read_bytes()
        assert b'\r\n' in data, name
        without_crlf = data.replace(b'\r\n', b'')
        assert b'\n' not in without_crlf, name
        assert b'\r' not in without_crlf, name

    ids = (result / 'combined_384_plate_ids.txt').read_bytes().split(b'\r\n')
    assert len(ids) == 385
    assert ids.count(b'') == 17  # 16 empty wells + trailing empty after final CRLF
