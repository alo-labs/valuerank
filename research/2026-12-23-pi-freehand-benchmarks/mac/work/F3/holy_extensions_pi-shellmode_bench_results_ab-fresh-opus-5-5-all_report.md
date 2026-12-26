# ab-fresh-opus-5-5-all

ab on claude-opus-5-5; judge claude-sonnet-5-5; AutomationBench tool schemas upstream; arms: freehand = freehand (3a712af82a5a), default = pi:default, codemode = pi:codemode, direct = pi:direct, candidate = worktree (a58bc248003f)

| arm | runs | median peak prompt | edits | undos | request errors | handoff ok / missing / malformed |
|---|---|---|---|---|---|---|
| freehand | 0 | - | 0 | 0 | 0 | - |
| default | 120 | 17,867 | 0 | 0 | 1 | - |
| codemode | 120 | 17,816 | 0 | 0 | 1 | - |
| direct | 120 | 22,246 | 0 | 0 | 0 | - |
| candidate | 120 | 12,982 | 0 | 0 | 0 | - |

## Candidate against freehand

**Primary.** R = 0.781 over 40 tasks (geomean of median candidate / median freehand cost), two-sided sign-flip p = 0.0000.

| task | ratio |
|---|---|
| finance-4001 | 0.965 |
| finance-4003 | 0.880 |
| finance-4021 | 0.916 |
| finance-4042 | 1.032 |
| finance-4045 | 0.815 |
| finance-4052 | 0.808 |
| finance-4087 | 1.022 |
| finance-4089 | 0.727 |
| hr-5009 | 1.040 |
| hr-5046 | 0.676 |
| hr-5054 | 0.841 |
| hr-5063 | 0.589 |
| hr-5066 | 0.760 |
| hr-5102 | 0.523 |
| hr-5114 | 1.001 |
| hr-5131 | 0.690 |
| marketing-1072 | 0.747 |
| marketing-1077 | 0.881 |
| marketing-1078 | 0.760 |
| marketing-1084 | 0.674 |
| marketing-1120 | 0.676 |
| marketing-1132 | 0.851 |
| marketing-1136 | 0.763 |
| marketing-1207 | 0.819 |
| operations-1202 | 0.649 |
| operations-1206 | 0.713 |
| operations-1208 | 0.707 |
| operations-1217 | 0.802 |
| operations-1326 | 0.755 |
| operations-1332 | 0.904 |
| operations-1347 | 0.672 |
| operations-1374 | 0.692 |
| sales-520 | 0.652 |
| support-1415 | 0.710 |
| support-1425 | 0.793 |
| support-1427 | 0.883 |
| support-1463 | 0.776 |
| support-1472 | 0.782 |
| support-1473 | 0.773 |
| support-1478 | 0.883 |

**Gate.** Candidate solved 39, freehand 49 over 120 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.0106 that the candidate solves fewer: FAIL.

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median freehand, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | freehand cost per solved |
|---|---|---|---|---|
| all | 0.806 | 0.933 | $0.4112 | $0.4080 |

## Candidate against default

**Primary.** R = 0.807 over 40 tasks (geomean of median candidate / median default cost), two-sided sign-flip p = 0.0000.

| task | ratio |
|---|---|
| finance-4001 | 0.835 |
| finance-4003 | 0.968 |
| finance-4021 | 0.968 |
| finance-4042 | 0.916 |
| finance-4045 | 0.778 |
| finance-4052 | 0.921 |
| finance-4087 | 0.898 |
| finance-4089 | 0.952 |
| hr-5009 | 0.995 |
| hr-5046 | 0.854 |
| hr-5054 | 0.888 |
| hr-5063 | 0.606 |
| hr-5066 | 0.785 |
| hr-5102 | 0.670 |
| hr-5114 | 0.986 |
| hr-5131 | 0.833 |
| marketing-1072 | 0.860 |
| marketing-1077 | 0.662 |
| marketing-1078 | 0.727 |
| marketing-1084 | 0.671 |
| marketing-1120 | 0.715 |
| marketing-1132 | 0.846 |
| marketing-1136 | 0.894 |
| marketing-1207 | 0.716 |
| operations-1202 | 0.785 |
| operations-1206 | 0.510 |
| operations-1208 | 0.809 |
| operations-1217 | 0.919 |
| operations-1326 | 0.795 |
| operations-1332 | 0.672 |
| operations-1347 | 0.760 |
| operations-1374 | 0.750 |
| sales-520 | 0.638 |
| support-1415 | 0.812 |
| support-1425 | 0.817 |
| support-1427 | 0.976 |
| support-1463 | 0.850 |
| support-1472 | 0.884 |
| support-1473 | 0.861 |
| support-1478 | 0.844 |

**Gate.** Candidate solved 39, default 39 over 120 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.6047 that the candidate solves fewer: PASS.

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median default, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | default cost per solved |
|---|---|---|---|---|
| all | 0.896 | 1.016 | $0.4112 | $0.4982 |

## Candidate against codemode

**Primary.** R = 0.811 over 40 tasks (geomean of median candidate / median codemode cost), two-sided sign-flip p = 0.0000.

| task | ratio |
|---|---|
| finance-4001 | 0.829 |
| finance-4003 | 0.880 |
| finance-4021 | 0.985 |
| finance-4042 | 1.144 |
| finance-4045 | 0.852 |
| finance-4052 | 0.930 |
| finance-4087 | 0.540 |
| finance-4089 | 0.663 |
| hr-5009 | 0.996 |
| hr-5046 | 1.009 |
| hr-5054 | 0.972 |
| hr-5063 | 0.739 |
| hr-5066 | 0.721 |
| hr-5102 | 0.753 |
| hr-5114 | 1.113 |
| hr-5131 | 0.813 |
| marketing-1072 | 0.748 |
| marketing-1077 | 0.601 |
| marketing-1078 | 0.738 |
| marketing-1084 | 0.677 |
| marketing-1120 | 0.696 |
| marketing-1132 | 0.768 |
| marketing-1136 | 0.881 |
| marketing-1207 | 0.795 |
| operations-1202 | 0.771 |
| operations-1206 | 0.654 |
| operations-1208 | 0.833 |
| operations-1217 | 1.039 |
| operations-1326 | 0.797 |
| operations-1332 | 0.673 |
| operations-1347 | 0.669 |
| operations-1374 | 0.730 |
| sales-520 | 0.663 |
| support-1415 | 0.821 |
| support-1425 | 0.907 |
| support-1427 | 0.891 |
| support-1463 | 0.903 |
| support-1472 | 0.915 |
| support-1473 | 0.819 |
| support-1478 | 0.983 |

**Gate.** Candidate solved 39, codemode 45 over 120 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.0730 that the candidate solves fewer: PASS.

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median codemode, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | codemode cost per solved |
|---|---|---|---|---|
| all | 0.910 | 1.029 | $0.4112 | $0.4241 |

## Candidate against direct

**Primary.** R = 0.517 over 40 tasks (geomean of median candidate / median direct cost), two-sided sign-flip p = 0.0000.

| task | ratio |
|---|---|
| finance-4001 | 0.733 |
| finance-4003 | 0.571 |
| finance-4021 | 0.546 |
| finance-4042 | 0.512 |
| finance-4045 | 0.597 |
| finance-4052 | 0.678 |
| finance-4087 | 0.687 |
| finance-4089 | 0.460 |
| hr-5009 | 0.555 |
| hr-5046 | 0.420 |
| hr-5054 | 0.556 |
| hr-5063 | 0.333 |
| hr-5066 | 0.446 |
| hr-5102 | 0.427 |
| hr-5114 | 0.331 |
| hr-5131 | 0.442 |
| marketing-1072 | 0.832 |
| marketing-1077 | 0.529 |
| marketing-1078 | 0.626 |
| marketing-1084 | 0.703 |
| marketing-1120 | 0.427 |
| marketing-1132 | 0.522 |
| marketing-1136 | 0.738 |
| marketing-1207 | 0.593 |
| operations-1202 | 0.512 |
| operations-1206 | 0.528 |
| operations-1208 | 0.549 |
| operations-1217 | 0.650 |
| operations-1326 | 0.543 |
| operations-1332 | 0.637 |
| operations-1347 | 0.414 |
| operations-1374 | 0.552 |
| sales-520 | 0.556 |
| support-1415 | 0.384 |
| support-1425 | 0.345 |
| support-1427 | 0.394 |
| support-1463 | 0.414 |
| support-1472 | 0.460 |
| support-1473 | 0.554 |
| support-1478 | 0.436 |

**Gate.** Candidate solved 39, direct 41 over 120 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.4018 that the candidate solves fewer: PASS.

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median direct, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | direct cost per solved |
|---|---|---|---|---|
| all | 0.664 | 1.094 | $0.4112 | $0.7634 |
