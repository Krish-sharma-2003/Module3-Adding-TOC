# app/data.py

MODULE_3_QUALITY = {
    "module": "3",
    "title": "Quality",
    "children": [
        {
            "section_code": "3.2",
            "title": "Body of data",
            "children": [
                {
                    "section_code": "3.2.S",
                    "title": "Drug substance [name, manufacturer]",
                    "children": [
                        {
                            "section_code": "3.2.S.1",
                            "title": "General information",
                            "children": [
                                {"section_code": "3.2.S.1.1", "title": "Nomenclature", "is_leaf": True},
                                {"section_code": "3.2.S.1.2", "title": "Structure", "is_leaf": True},
                                {"section_code": "3.2.S.1.3", "title": "General properties", "is_leaf": True},
                            ],
                        },
                        {
                            "section_code": "3.2.S.2",
                            "title": "Manufacture",
                            "children": [
                                {"section_code": "3.2.S.2.1", "title": "Manufacturer(s)", "is_leaf": True},
                                {
                                    "section_code": "3.2.S.2.2",
                                    "title": "Description of Manufacturing Process and Process Controls",
                                    "is_leaf": True,
                                },
                                {"section_code": "3.2.S.2.3", "title": "Control of Materials", "is_leaf": True},
                                {
                                    "section_code": "3.2.S.2.4",
                                    "title": "Controls of Critical Steps and Intermediates",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.S.2.5",
                                    "title": "Process Validation and/or Evaluation",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.S.2.6",
                                    "title": "Manufacturing Process Development",
                                    "is_leaf": True,
                                },
                            ],
                        },
                        {
                            "section_code": "3.2.S.3",
                            "title": "Characterization",
                            "children": [
                                {
                                    "section_code": "3.2.S.3.1",
                                    "title": "Elucidation of Structure and other Characteristics",
                                    "is_leaf": True,
                                },
                                {"section_code": "3.2.S.3.2", "title": "Impurities", "is_leaf": True},
                            ],
                        },
                        {
                            "section_code": "3.2.S.4",
                            "title": "Control of drug substance",
                            "children": [
                                {"section_code": "3.2.S.4.1", "title": "Specification", "is_leaf": True},
                                {"section_code": "3.2.S.4.2", "title": "Analytical Procedures", "is_leaf": True},
                                {
                                    "section_code": "3.2.S.4.3",
                                    "title": "Validation of Analytical Procedures",
                                    "is_leaf": True,
                                },
                                {"section_code": "3.2.S.4.4", "title": "Batch Analyses", "is_leaf": True},
                                {
                                    "section_code": "3.2.S.4.5",
                                    "title": "Justification of Specification",
                                    "is_leaf": True,
                                },
                            ],
                        },
                        {
                            "section_code": "3.2.S.5",
                            "title": "Reference standards or materials",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.S.6",
                            "title": "Container closure systems",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.S.7",
                            "title": "Stability",
                            "children": [
                                {
                                    "section_code": "3.2.S.7.1",
                                    "title": "Stability Summary and Conclusions",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.S.7.2",
                                    "title": "Post Approval Stability Protocol and Stability Commitment",
                                    "is_leaf": True,
                                },
                                {"section_code": "3.2.S.7.3", "title": "Stability Data", "is_leaf": True},
                            ],
                        },
                    ],
                },
                {
                    "section_code": "3.2.P",
                    "title": "Drug product [name, dosage form, manufacturer]",
                    "children": [
                        {
                            "section_code": "3.2.P.1",
                            "title": "Description and composition of the drug product",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.P.2",
                            "title": "Pharmaceutical development",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.P.3",
                            "title": "Manufacture",
                            "children": [
                                {"section_code": "3.2.P.3.1", "title": "Manufacturer(s)", "is_leaf": True},
                                {"section_code": "3.2.P.3.2", "title": "Batch Formula", "is_leaf": True},
                                {
                                    "section_code": "3.2.P.3.3",
                                    "title": "Description of Manufacturing Process and Process Controls",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.3.4",
                                    "title": "Controls of Critical Steps and Intermediates",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.3.5",
                                    "title": "Process Validation and/or Evaluation",
                                    "is_leaf": True,
                                },
                            ],
                        },
                        {
                            "section_code": "3.2.P.4",
                            "title": "Control of excipients [name]",
                            "children": [
                                {"section_code": "3.2.P.4.1", "title": "Specification(s)", "is_leaf": True},
                                {"section_code": "3.2.P.4.2", "title": "Analytical Procedures", "is_leaf": True},
                                {
                                    "section_code": "3.2.P.4.3",
                                    "title": "Validation of Analytical Procedures",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.4.4",
                                    "title": "Justification of Specifications",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.4.5",
                                    "title": "Excipients of Human or Animal Origin",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.4.6",
                                    "title": "Novel Excipients",
                                    "is_leaf": True,
                                },
                            ],
                        },
                        {
                            "section_code": "3.2.P.5",
                            "title": "Control of drug product",
                            "children": [
                                {"section_code": "3.2.P.5.1", "title": "Specification(s)", "is_leaf": True},
                                {"section_code": "3.2.P.5.2", "title": "Analytical Procedures", "is_leaf": True},
                                {
                                    "section_code": "3.2.P.5.3",
                                    "title": "Validation of Analytical Procedures",
                                    "is_leaf": True,
                                },
                                {"section_code": "3.2.P.5.4", "title": "Batch Analyses", "is_leaf": True},
                                {
                                    "section_code": "3.2.P.5.5",
                                    "title": "Characterization of Impurities",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.5.6",
                                    "title": "Justification of Specification(s)",
                                    "is_leaf": True,
                                },
                            ],
                        },
                        {
                            "section_code": "3.2.P.6",
                            "title": "Reference standards or materials",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.P.7",
                            "title": "Container closure system",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.P.8",
                            "title": "Stability",
                            "children": [
                                {
                                    "section_code": "3.2.P.8.1",
                                    "title": "Stability Summary and Conclusion",
                                    "is_leaf": True,
                                },
                                {
                                    "section_code": "3.2.P.8.2",
                                    "title": "Postapproval Stability Protocol and Stability Commitment",
                                    "is_leaf": True,
                                },
                                {"section_code": "3.2.P.8.3", "title": "Stability Data", "is_leaf": True},
                            ],
                        },
                    ],
                },
                {
                    "section_code": "3.2.A",
                    "title": "Appendices",
                    "children": [
                        {
                            "section_code": "3.2.A.1",
                            "title": "Facilities and Equipment [name, manufacturer]",
                            "is_leaf": True,
                        },
                        {
                            "section_code": "3.2.A.2",
                            "title": "Adventitious agents safety evaluation [name, dosage form, manufacturer]",
                            "is_leaf": True,
                        },
                        {"section_code": "3.2.A.3", "title": "Novel excipients", "is_leaf": True},
                    ],
                },
                {
                    "section_code": "3.2.R",
                    "title": "Regional information",
                    "is_leaf": True,
                },
                {
                    "section_code": "3.3",
                    "title": "Literature references",
                    "is_leaf": True,
                },
            ],
        }
    ],
}
