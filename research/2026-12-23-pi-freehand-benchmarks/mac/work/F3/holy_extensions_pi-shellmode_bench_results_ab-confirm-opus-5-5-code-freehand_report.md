# ab-confirm-opus-5-5-code-freehand

ab on claude-opus-5-5; judge claude-sonnet-5-5; arms: freehand = freehand (3a712af82a5a), default = pi:default, codemode = pi:codemode, candidate = worktree (18f930c33f7c)

| arm | runs | median peak prompt | edits | undos | request errors | handoff ok / missing / malformed |
|---|---|---|---|---|---|---|
| freehand | 0 | - | 0 | 0 | 0 | - |
| default | 60 | 28,927 | 0 | 0 | 0 | - |
| codemode | 60 | 29,767 | 0 | 0 | 0 | - |
| candidate | 60 | 29,944 | 0 | 0 | 0 | - |

## Candidate against freehand

**Primary.** R = 1.082 over 20 tasks (geomean of median candidate / median freehand cost), two-sided sign-flip p = 0.0905 (exact).

| task | ratio |
|---|---|
| 127933-radnor-portal-handoff | 1.732 |
| 39f287-briarlane-review-note | 1.019 |
| 3b2664-inbox-priya-sorting | 1.149 |
| 446234-fastship-department-charges | 1.107 |
| 507c59-storefront-plugin-deploy | 1.117 |
| 78111f-eastlake-clinic-reply | 1.286 |
| 79115d-make-text-note | 1.177 |
| 7a1d9e-eastvale-board-pivot | 1.088 |
| HKUDS__nanobot-4129 | 1.152 |
| a2439e-marta-outbound-packet | 1.102 |
| apache__hugegraph-3037 | 0.944 |
| b6e11d-calculate-total-shipping-emissions | 0.917 |
| bb5136-ridership-publish-hold | 1.233 |
| e75ffc-patientbilling-cache-owner | 1.208 |
| fallow-rs__fallow-824 | 1.129 |
| harbor-framework__harbor-1764 | 1.033 |
| helidon-io__helidon-11979 | 0.948 |
| kubernetes-sigs__kueue-11619 | 0.836 |
| langchain4j__langchain4j-5315 | 0.628 |
| ueberdosis__tiptap-7896 | 1.244 |

**Gate.** Candidate solved 48, freehand 48 over 60 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.6367 that the candidate solves fewer: PASS.

**By source.** The same rule over each source's tasks alone.

| source | tasks | R | p | candidate solved | freehand solved | gate p | gate |
|---|---|---|---|---|---|---|---|
| shellbench | 12 | 1.164 | 0.0020 | 30 | 29 | 0.8125 | PASS |
| swe-rebench | 8 | 0.970 | 0.7422 | 18 | 19 | 0.5000 | PASS |

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median freehand, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | freehand cost per solved |
|---|---|---|---|---|
| all | 1.019 | 0.910 | $0.4040 | $0.3765 |
| shellbench | 1.026 | 1.003 | $0.3545 | $0.3133 |
| swe-rebench | 1.007 | 0.787 | $0.4864 | $0.4729 |

## Candidate against default

**Primary.** R = 1.008 over 20 tasks (geomean of median candidate / median default cost), two-sided sign-flip p = 0.7797 (exact).

| task | ratio |
|---|---|
| 127933-radnor-portal-handoff | 1.333 |
| 39f287-briarlane-review-note | 1.193 |
| 3b2664-inbox-priya-sorting | 0.973 |
| 446234-fastship-department-charges | 0.895 |
| 507c59-storefront-plugin-deploy | 0.943 |
| 78111f-eastlake-clinic-reply | 1.189 |
| 79115d-make-text-note | 1.015 |
| 7a1d9e-eastvale-board-pivot | 0.857 |
| HKUDS__nanobot-4129 | 1.251 |
| a2439e-marta-outbound-packet | 0.923 |
| apache__hugegraph-3037 | 0.966 |
| b6e11d-calculate-total-shipping-emissions | 0.845 |
| bb5136-ridership-publish-hold | 0.985 |
| e75ffc-patientbilling-cache-owner | 0.990 |
| fallow-rs__fallow-824 | 1.124 |
| harbor-framework__harbor-1764 | 0.968 |
| helidon-io__helidon-11979 | 0.883 |
| kubernetes-sigs__kueue-11619 | 0.989 |
| langchain4j__langchain4j-5315 | 0.918 |
| ueberdosis__tiptap-7896 | 1.085 |

**Gate.** Candidate solved 48, default 47 over 60 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.8125 that the candidate solves fewer: PASS.

**By source.** The same rule over each source's tasks alone.

| source | tasks | R | p | candidate solved | default solved | gate p | gate |
|---|---|---|---|---|---|---|---|
| shellbench | 12 | 1.002 | 0.9541 | 30 | 29 | 0.8125 | PASS |
| swe-rebench | 8 | 1.017 | 0.7266 | 18 | 18 | 1.0000 | PASS |

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median default, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | default cost per solved |
|---|---|---|---|---|
| all | 1.028 | 0.999 | $0.4040 | $0.4045 |
| shellbench | 0.971 | 0.962 | $0.3545 | $0.3645 |
| swe-rebench | 1.122 | 1.057 | $0.4864 | $0.4691 |

## Candidate against codemode

**Primary.** R = 1.045 over 20 tasks (geomean of median candidate / median codemode cost), two-sided sign-flip p = 0.1188 (exact).

| task | ratio |
|---|---|
| 127933-radnor-portal-handoff | 1.414 |
| 39f287-briarlane-review-note | 1.241 |
| 3b2664-inbox-priya-sorting | 1.002 |
| 446234-fastship-department-charges | 1.009 |
| 507c59-storefront-plugin-deploy | 1.062 |
| 78111f-eastlake-clinic-reply | 1.157 |
| 79115d-make-text-note | 0.953 |
| 7a1d9e-eastvale-board-pivot | 1.031 |
| HKUDS__nanobot-4129 | 1.035 |
| a2439e-marta-outbound-packet | 1.091 |
| apache__hugegraph-3037 | 1.155 |
| b6e11d-calculate-total-shipping-emissions | 0.915 |
| bb5136-ridership-publish-hold | 0.963 |
| e75ffc-patientbilling-cache-owner | 1.082 |
| fallow-rs__fallow-824 | 1.094 |
| harbor-framework__harbor-1764 | 0.902 |
| helidon-io__helidon-11979 | 0.928 |
| kubernetes-sigs__kueue-11619 | 1.015 |
| langchain4j__langchain4j-5315 | 0.839 |
| ueberdosis__tiptap-7896 | 1.171 |

**Gate.** Candidate solved 48, codemode 45 over 60 (task, rep) pairs graded in both arms; one-sided exact sign test p = 0.8867 that the candidate solves fewer: PASS.

**By source.** The same rule over each source's tasks alone.

| source | tasks | R | p | candidate solved | codemode solved | gate p | gate |
|---|---|---|---|---|---|---|---|
| shellbench | 12 | 1.069 | 0.0757 | 30 | 26 | 0.9648 | PASS |
| swe-rebench | 8 | 1.011 | 0.8047 | 18 | 19 | 0.5000 | PASS |

**Secondary, not part of the rule.** Agent time and turns are the geomean over tasks of median candidate / median codemode, as R is for cost. Cost per solved run is an arm's agent cost over its solved runs.

| source | agent time ratio | turns ratio | candidate cost per solved | codemode cost per solved |
|---|---|---|---|---|
| all | 1.148 | 1.176 | $0.4040 | $0.4085 |
| shellbench | 1.134 | 1.165 | $0.3545 | $0.3809 |
| swe-rebench | 1.170 | 1.195 | $0.4864 | $0.4463 |
