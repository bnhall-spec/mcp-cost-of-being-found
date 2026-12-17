# listed host: aggregates for "The Cost of Being Found" v2
Generated 2026-12-17 15:23 UTC. Listing 2026-08-12 17:25 UTC. Data 2025-12-08 to 2026-12-16 (last complete day). 12 access logs, 1 MCP logs; 1,378,937 distinct lines (7,513 duplicates across overlapping archives dropped, 34,636 unparsed: request-line timeouts and non-HTTP bytes). Owner and server addresses excluded. Sources are counted by salted hash; no address, query string or OAuth value is in this file.

## 1. Window, totals, before and after
|  | value |
|---|---|
| days after the listing (to last complete day) | 126 |
| requests after | 780,509 |
| MCP-endpoint requests after | 186,146 |
| MCP requests / day after | 1477.35 |
| MCP requests / day before, in these logs | 0.71 |
| paper's pre-listing baseline | 6.4 / day |
| ratio after / 6.4 | 230.8 |

Weekly (week 0 starts on the listing day):
| week | dates | days | requests | MCP requests | MCP/day | MCP sources |
|---|---|---|---|---|---|---|
| 0 | 2026-08-13..2026-08-18 | 6 | 24,306 | 4,776 | 796.0 | 316 |
| 1 | 2026-08-19..2026-08-25 | 7 | 35,799 | 7,125 | 1017.9 | 377 |
| 2 | 2026-08-26..2026-09-01 | 7 | 61,617 | 7,082 | 1011.7 | 357 |
| 3 | 2026-09-02..2026-09-08 | 7 | 31,862 | 7,689 | 1098.4 | 361 |
| 4 | 2026-09-09..2026-09-15 | 7 | 31,233 | 9,130 | 1304.3 | 448 |
| 5 | 2026-09-16..2026-09-22 | 7 | 35,397 | 11,647 | 1663.9 | 445 |
| 6 | 2026-09-23..2026-09-29 | 7 | 48,802 | 12,076 | 1725.1 | 440 |
| 7 | 2026-09-30..2026-10-06 | 7 | 37,534 | 8,793 | 1256.1 | 521 |
| 8 | 2026-10-07..2026-10-13 | 7 | 55,533 | 10,993 | 1570.4 | 614 |
| 9 | 2026-10-14..2026-10-20 | 7 | 47,540 | 11,203 | 1600.4 | 860 |
| 10 | 2026-10-21..2026-10-27 | 7 | 44,810 | 10,693 | 1527.6 | 832 |
| 11 | 2026-10-28..2026-11-03 | 7 | 44,658 | 10,437 | 1491.0 | 839 |
| 12 | 2026-11-04..2026-11-10 | 7 | 39,037 | 10,025 | 1432.1 | 831 |
| 13 | 2026-11-11..2026-11-17 | 7 | 43,283 | 10,168 | 1452.6 | 825 |
| 14 | 2026-11-18..2026-11-24 | 7 | 44,337 | 12,112 | 1730.3 | 932 |
| 15 | 2026-11-25..2026-12-01 | 7 | 40,366 | 10,359 | 1479.9 | 857 |
| 16 | 2026-12-02..2026-12-08 | 7 | 50,453 | 13,735 | 1962.1 | 921 |
| 17 | 2026-12-09..2026-12-15 | 7 | 54,505 | 15,202 | 2171.7 | 1315 |
| 18 | 2026-12-16..2026-12-16 | 1 | 9,437 | 2,901 | 2901.0 | 393 |

Daily MCP requests, least-squares line against day number:
| span | days | mean/day | slope/day | R² |
|---|---|---|---|---|
| full | 126 | 1477.35 | 7.704 | 0.5196 |
| weeks_0_5 | 41 | 1157.29 | 22.101 | 0.6912 |
| weeks_6_N | 85 | 1631.73 | 6.461 | 0.2439 |

## 2. Top 15 declared clients (initialize clientInfo name, else user-agent product)
| client | class | JSON-RPC requests | sources | max bytes | tools/call | OAuth requests | ≤4,096 B |
|---|---|---|---|---|---|---|---|
| mcpbeat | monitor / scorer | 21398 | 1 | 14094 | 0 | 5 | 97.4% |
| node | library / SDK | 14383 | 661 | 63030 | 27 | 1430 | 97.3% |
| rokmcp-collector | registry / crawler | 6553 | 2 | 14954 | 0 | 0 | 96.7% |
| zevruna-monitor | monitor / scorer | 6108 | 877 | 2939 | 0 | 0 | 100.0% |
| Python | library / SDK | 4682 | 102 | 15048 | 0 | 92 | 94.7% |
| (none) | other | 4012 | 220 | 14954 | 352 | 874 | 91.3% |
| codex-mcp-client | other | 3356 | 12 | 19190 | 17 | 4000 | 77.3% |
| histor | other | 2791 | 3 | 14185 | 0 | 0 | 63.7% |
| BrickBlueBot | registry / crawler | 2348 | 7 | 14954 | 44 | 54 | 92.3% |
| alalanet-prober | monitor / scorer | 1998 | 4 | 14094 | 0 | 0 | 97.4% |
| Claude-User | assistant / IDE | 1868 | 97 | 58632 | 85 | 3 | 83.5% |
| AgentRankProbe | monitor / scorer | 1802 | 1 | 11033 | 0 | 0 | 96.7% |
| agent-evidence-scanner | registry / crawler | 1769 | 2 | 15045 | 0 | 886 | 97.0% |
| undici | library / SDK | 1651 | 209 | 14188 | 2 | 105 | 97.8% |
| python-httpx | library / SDK | 1486 | 131 | 15048 | 2 | 81 | 89.0% |

Share of all MCP responses ≤ 4,096 bytes: 92.9% of 185,212.

Polling:
| monitor | requests | sources | median gap (s) | per day |
|---|---|---|---|---|
| SentinelOracle | 1364 | 2 | 3692 | 10.8 |
| mcpbeat | 33113 | 1 | 2 | 262.8 |

## 3. JSON-RPC methods
| method | requests |
|---|---|
| initialize | 53,850 |
| tools/list | 45,416 |
| tools/call | 1,299 |
| resources/list | 3,059 |
| prompts/list | 2,663 |
| resources/templates/list | 624 |
| notifications/initialized | 173 |
| server/discover | 11,879 |
| ping | 2,430 |
| other standard | 11 |
| not in the spec (all) | 1821 |

tools/list : tools/call = 35.0 : 1.
| tools/call outcome | count |
|---|---|
| unauthorized | 486 |
| ok | 370 |
| error | 253 |
| tool_error | 190 |
| top tools/call callers | calls |
|---|---|
| (none) | 352 |
| Go-http-client | 162 |
| Muse-PersonalAgent | 97 |

Daily 01:02 UTC Go-http-client tools/call: seen on 50 days.

## 4. server/discover against initialize, by month
| month | server/discover | initialize | discover / initialize |
|---|---|---|---|
| 2026-08 | 241 | 5039 | 4.8% |
| 2026-09 | 1482 | 10885 | 13.6% |
| 2026-10 | 2897 | 13309 | 21.8% |
| 2026-11 | 3692 | 14911 | 24.8% |
| 2026-12 | 3567 | 9706 | 36.8% |
| top server/discover user agents | requests |
|---|---|
| rokmcp-collector | 3417 |
| Claude-User | 1530 |
| histor | 1199 |
| node | 1192 |
| agent-evidence-scanner | 442 |
| (none) | 415 |
| protogrid-probe | 347 |
| EveryMCP-Probe | 256 |
| supermarket-probe | 246 |
| agent-collector | 241 |

Recurring methods not in the spec (seen on 2+ days):
| method | requests | days | sources |
|---|---|---|---|
| message/send | 879 | 92 | 58 |
| brick/liveness-probe | 372 | 49 | 2 |
| SendMessage | 160 | 70 | 7 |
| tasks/get | 115 | 44 | 15 |
| GetTask | 89 | 42 | 5 |
| this/method/does/not/exist | 53 | 50 | 1 |
| skills/list | 53 | 12 | 3 |
| mcp-index/does-not-exist | 41 | 36 | 38 |
| bursia/no_existe | 18 | 10 | 14 |
| boternity/index-unknown-method | 10 | 10 | 1 |
| toolhand/no-such-method | 3 | 3 | 1 |
| mcpvet/does-not-exist | 2 | 2 | 1 |
| subscriptions/listen | 2 | 2 | 2 |
| tasks/send | 2 | 2 | 1 |
| events/list | 2 | 2 | 2 |

## 5. RFC 9728 discovery funnel (distinct sources reaching each step)
| step | sources (any) | of those, also made an MCP request | share of step 1 |
|---|---|---|---|
| 1 /mcp request | 9245 | 9245 | 100.0% |
| 2 401 or protected-resource metadata | 514 | 369 | 4.0% |
| 3 authorization-server metadata | 290 | 233 | 2.5% |
| 4 client registration | 67 | 7 | 0.1% |
| 5 authorize | 13 | 6 | 0.1% |
| 6 token | 10 | 6 | 0.1% |

GET to the POST-only MCP endpoint answered 405: 17,005.
| month | GET 405 |
|---|---|
| 2026-08 | 2280 |
| 2026-09 | 4778 |
| 2026-10 | 5742 |
| 2026-11 | 3324 |
| 2026-12 | 881 |
| user agent | GET 405 | sources |
|---|---|---|
| node | 6460 | 253 |
| Bun | 3327 | 59 |
| zevruna-monitor | 1527 | 877 |
| rokmcp-collector | 1146 | 2 |
| AgentRankProbe | 839 | 1 |
| ShadowGraph-AgentMonitor | 759 | 675 |
| (browser) | 227 | 176 |
| undici | 208 | 128 |
| GolemreachTrustBot | 203 | 1 |
| jishie-probe | 191 | 48 |

node: 6460, Bun: 3327.

## 6. User-agent dispersion and hostile requests
Sources wearing 2+ different vendor identities (crawler, scanner or client names): 416.
| identities | sources |
|---|---|
| 2 | 338 |
| 3 | 25 |
| 4 | 12 |
| 5 | 4 |
| 6+ | 37 |
| identity combination (first 4) | sources |
|---|---|
| facebookexternalhit + meta-externalagent | 92 |
| bingbot + googlebot | 39 |
| curl + zgrab | 29 |
| claude-user + curl | 25 |
| curl + go-http-client | 16 |
| chatgpt-user + googlebot | 15 |
| bun + googlebot | 15 |
| curl + node | 14 |
| claude-user + python-httpx | 13 |
| amazonbot + applebot + baiduspider + bingbot | 11 |

Hostile requests by class:
| class | requests | per day after listing | sources |
|---|---|---|---|
| env_secrets | 117032 | 399.1 | 7197 |
| vite_devserver | 2195 | 14.0 | 116 |
| cve_2026_39364 | 710 | 5.27 | 30 |
| traversal | 5758 | 18.37 | 181 |
| wordpress | 82602 | 183.56 | 2706 |
| php_probe | 35709 | 50.54 | 2212 |
| admin_infra | 6812 | 33.91 | 1670 |
| backup_dump | 12930 | 39.42 | 750 |

Sources sending any hostile request: 11,613.
| hostile user agent | requests |
|---|---|
| (browser) | 163385 |
| (none) | 34161 |
| curl | 15247 |
| feroxbuster | 13393 |
| Go-http-client | 7194 |
| Googlebot | 3170 |
| libredtail-http | 2522 |
| GPTBot | 1238 |
| WordPress | 841 |
| MerchantSecurityScanner | 631 |

MCP-shaped requests to paths this server never served (blind probes): 895 from 223 sources.
| month | blind probes |
|---|---|
| 2026-01 | 12 |
| 2026-02 | 18 |
| 2026-03 | 20 |
| 2026-04 | 21 |
| 2026-05 | 24 |
| 2026-06 | 18 |
| 2026-07 | 44 |
| 2026-08 | 72 |
| 2026-09 | 58 |
| 2026-10 | 103 |
| 2026-11 | 337 |
| 2026-12 | 168 |
| probe user agent | requests |
|---|---|
| Ziwei-Seat | 202 |
| python-httpx | 175 |
| BrickBlueBot | 162 |
| Infrawatch | 157 |
| (browser) | 89 |
| AgenstryBot | 57 |
| feroxbuster | 9 |
| python-httpx2 | 8 |
| Ziwei-S2Promote | 6 |
| Ziwei | 4 |

## 7. Requests per day by class and month (compare with the other server)
| class | 2025-12 | 2026-01 | 2026-02 | 2026-03 | 2026-04 | 2026-05 | 2026-06 | 2026-07 | 2026-08 | 2026-09 | 2026-10 | 2026-11 | 2026-12 | sources |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mcp_endpoint | 0.0 | 0.45 | 0.71 | 0.65 | 0.73 | 0.81 | 0.67 | 1.45 | 583.26 | 1429.63 | 1498.0 | 1520.53 | 2178.25 | 9245 |
| post_mcp | 0.0 | 0.13 | 0.21 | 0.32 | 0.33 | 0.39 | 0.27 | 0.68 | 485.87 | 1239.67 | 1283.61 | 1379.73 | 1979.38 | 7673 |
| oauth_discovery | 0.0 | 0.19 | 0.25 | 0.0 | 0.07 | 0.03 | 0.07 | 0.06 | 13.29 | 33.4 | 40.68 | 50.4 | 290.69 | 645 |
| agent_discovery | 0.17 | 0.1 | 0.04 | 0.06 | 0.17 | 0.13 | 0.3 | 0.52 | 43.23 | 55.5 | 68.42 | 141.03 | 250.81 | 1727 |
| env_secrets | 215.67 | 208.32 | 231.18 | 245.84 | 164.43 | 158.45 | 379.9 | 559.06 | 217.61 | 500.53 | 497.77 | 370.27 | 276.88 | 7197 |
| vite_devserver | 0.29 | 1.13 | 1.93 | 0.23 | 0.63 | 1.13 | 0.4 | 4.55 | 14.19 | 29.2 | 15.48 | 0.93 | 3.81 | 116 |
| cve_2026_39364 | 0.0 | 0.39 | 0.0 | 0.0 | 0.0 | 0.39 | 0.0 | 0.0 | 2.65 | 8.47 | 11.23 | 0.03 | 0.06 | 30 |
| traversal | 1.17 | 15.29 | 1.61 | 0.87 | 0.33 | 0.77 | 7.03 | 82.81 | 19.13 | 17.2 | 26.52 | 5.07 | 18.06 | 181 |
| wordpress | 875.46 | 323.32 | 145.89 | 166.32 | 197.8 | 113.94 | 50.43 | 170.03 | 484.61 | 144.77 | 118.13 | 86.2 | 28.94 | 2706 |
| php_probe | 92.29 | 211.19 | 214.39 | 53.1 | 177.97 | 28.03 | 41.07 | 163.61 | 40.03 | 54.6 | 65.1 | 48.13 | 27.81 | 2212 |
| admin_infra | 8.71 | 11.26 | 7.18 | 8.58 | 7.03 | 11.71 | 12.57 | 11.35 | 26.45 | 28.27 | 14.19 | 20.27 | 110.5 | 1670 |
| backup_dump | 8.29 | 17.74 | 19.75 | 50.13 | 26.17 | 11.61 | 19.5 | 104.97 | 14.1 | 33.33 | 51.61 | 53.03 | 28.88 | 750 |
