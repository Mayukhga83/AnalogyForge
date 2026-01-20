from src.data_loader import get_case
from src.exports import analysis_to_json, analysis_to_markdown, mappings_to_csv


def test_exports_contain_expected_sections():
    analysis = get_case("S1").reference_analysis
    assert "Bounded transfer hypothesis" in analysis_to_markdown(analysis)
    assert '"semantic_profile"' in analysis_to_json(analysis)
    assert "mapping_id" in mappings_to_csv(analysis)
