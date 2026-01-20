from src.data_loader import load_evaluation_cases


def test_reference_ids_are_internally_consistent():
    for case in load_evaluation_cases():
        analysis = case.reference_analysis
        source_ids = {relation.id for relation in analysis.source_graph.relations}
        target_ids = {relation.id for relation in analysis.target_graph.relations}
        mapping_ids = {mapping.id for mapping in analysis.mappings}

        assert all(mapping.source_relation_id in source_ids for mapping in analysis.mappings)
        assert all(
            mapping.target_relation_id is None or mapping.target_relation_id in target_ids
            for mapping in analysis.mappings
        )
        assert all(
            mapping_id in mapping_ids
            for claim in analysis.rationale_claims
            for mapping_id in claim.supporting_mapping_ids
        )
        assert all(
            mapping_id in mapping_ids
            for mapping_id in analysis.hypothesis.supporting_mapping_ids
        )
        assert all(
            mapping_id in mapping_ids
            for breakpoint in analysis.breakpoints
            for mapping_id in breakpoint.affected_mapping_ids
        )
