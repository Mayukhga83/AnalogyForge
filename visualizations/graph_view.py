"""Interactive relational mapping graph rendered with PyVis."""

from __future__ import annotations

import html

from pyvis.network import Network

from src.schemas import AlignmentType, AuditAnalysis


ALIGNMENT_STYLE = {
    AlignmentType.EXACT: ("#67e8f9", 4, False),
    AlignmentType.STRONG: ("#7c8cff", 4, False),
    AlignmentType.PARTIAL: ("#fbbf24", 3, True),
    AlignmentType.METAPHORICAL: ("#c084fc", 2, True),
    AlignmentType.CONTRADICTORY: ("#fb7185", 3, True),
    AlignmentType.UNMAPPED: ("#64748b", 2, True),
}


def _relation_label(subject: str, predicate: str, obj: str) -> str:
    return f"{subject}\n— {predicate} →\n{obj}"


def build_relation_graph_html(analysis: AuditAnalysis, height: int = 700) -> str:
    net = Network(
        height=f"{height}px",
        width="100%",
        bgcolor="#0b1020",
        font_color="#e5e7eb",
        directed=True,
        cdn_resources="in_line",
    )
    net.toggle_physics(False)

    net.add_node(
        "SOURCE_DOMAIN",
        label=analysis.source_graph.domain,
        title=html.escape(analysis.source_graph.summary),
        x=-720,
        y=0,
        fixed=True,
        shape="box",
        color="#334155",
        size=34,
        font={"size": 20, "face": "Inter"},
        borderWidth=2,
    )
    net.add_node(
        "TARGET_DOMAIN",
        label=analysis.target_graph.domain,
        title=html.escape(analysis.target_graph.summary),
        x=720,
        y=0,
        fixed=True,
        shape="box",
        color="#334155",
        size=34,
        font={"size": 20, "face": "Inter"},
        borderWidth=2,
    )

    source_relations = sorted(
        analysis.source_graph.relations, key=lambda relation: relation.salience, reverse=True
    )
    target_relations = sorted(
        analysis.target_graph.relations, key=lambda relation: relation.salience, reverse=True
    )

    spacing = 118
    source_offset = -((len(source_relations) - 1) * spacing) / 2
    target_offset = -((len(target_relations) - 1) * spacing) / 2

    for index, relation in enumerate(source_relations):
        node_id = f"SRC::{relation.id}"
        y = source_offset + index * spacing
        net.add_node(
            node_id,
            label=_relation_label(relation.subject, relation.predicate, relation.object),
            title=html.escape(
                f"{relation.relation_type.value} | salience {relation.salience:.2f} | "
                f"confidence {relation.confidence:.2f}\n{relation.evidence_span}"
            ),
            x=-310,
            y=y,
            fixed=True,
            shape="box",
            color={"background": "#172554", "border": "#60a5fa"},
            widthConstraint={"minimum": 190, "maximum": 250},
            margin=14,
            font={"size": 14, "face": "Inter", "multi": True},
            borderWidth=2,
        )
        net.add_edge(
            "SOURCE_DOMAIN",
            node_id,
            color="#475569",
            width=max(1.0, relation.salience * 3),
            title=f"Salience {relation.salience:.2f}",
        )

    for index, relation in enumerate(target_relations):
        node_id = f"TGT::{relation.id}"
        y = target_offset + index * spacing
        net.add_node(
            node_id,
            label=_relation_label(relation.subject, relation.predicate, relation.object),
            title=html.escape(
                f"{relation.relation_type.value} | salience {relation.salience:.2f} | "
                f"confidence {relation.confidence:.2f}\n{relation.evidence_span}"
            ),
            x=310,
            y=y,
            fixed=True,
            shape="box",
            color={"background": "#134e4a", "border": "#5eead4"},
            widthConstraint={"minimum": 190, "maximum": 250},
            margin=14,
            font={"size": 14, "face": "Inter", "multi": True},
            borderWidth=2,
        )
        net.add_edge(
            node_id,
            "TARGET_DOMAIN",
            color="#475569",
            width=max(1.0, relation.salience * 3),
            title=f"Salience {relation.salience:.2f}",
        )

    for mapping in analysis.mappings:
        source_id = f"SRC::{mapping.source_relation_id}"
        if source_id not in net.get_nodes():
            continue
        color, width, dashed = ALIGNMENT_STYLE[mapping.alignment_type]
        if mapping.target_relation_id:
            target_id = f"TGT::{mapping.target_relation_id}"
            if target_id not in net.get_nodes():
                continue
            net.add_edge(
                source_id,
                target_id,
                color=color,
                width=width,
                dashes=dashed,
                arrows="to",
                title=html.escape(
                    f"{mapping.id} · {mapping.alignment_type.value} · "
                    f"confidence {mapping.mapping_confidence:.2f}\n"
                    f"{mapping.explanation}\nLimitation: {mapping.limitation}"
                ),
            )
        else:
            unmapped_id = f"UNMAPPED::{mapping.id}"
            net.add_node(
                unmapped_id,
                label="No target mapping",
                title=html.escape(mapping.limitation),
                x=0,
                y=source_offset + len(source_relations) * spacing + 40,
                fixed=True,
                shape="ellipse",
                color="#475569",
                font={"size": 12},
            )
            net.add_edge(source_id, unmapped_id, color=color, width=width, dashes=True)

    net.set_options(
        """
        {
          "interaction": {"hover": true, "tooltipDelay": 80, "zoomView": true, "dragView": true},
          "edges": {"smooth": {"enabled": true, "type": "cubicBezier", "roundness": 0.22}},
          "nodes": {"shadow": {"enabled": true, "color": "rgba(0,0,0,0.28)", "size": 8}},
          "physics": {"enabled": false}
        }
        """
    )
    return net.generate_html(notebook=False)
