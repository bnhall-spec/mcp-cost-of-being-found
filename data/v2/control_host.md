# control host: aggregates for "The Cost of Being Found" v2
Generated 2026-12-17 15:21 UTC. Listing 2026-08-12 17:25 UTC. Data 2026-03-05 to 2026-12-16 (last complete day). 2 access logs, 0 MCP logs; 282,128 distinct lines (0 duplicates across overlapping archives dropped, 2,095 unparsed: request-line timeouts and non-HTTP bytes). Owner and server addresses excluded. Sources are counted by salted hash; no address, query string or OAuth value is in this file.

## 1. Window, totals, before and after
|  | value |
|---|---|
| days after the listing (to last complete day) | 126 |
| requests after | 140,617 |
| MCP-endpoint requests after | 302 |
| MCP requests / day after | 2.4 |
| MCP requests / day before, in these logs | 0.59 |
| paper's pre-listing baseline | 6.4 / day |
| ratio after / 6.4 | 0.4 |

Weekly (week 0 starts on the listing day):
| week | dates | days | requests | MCP requests | MCP/day | MCP sources |
|---|---|---|---|---|---|---|
| 0 | 2026-08-13..2026-08-18 | 6 | 4,341 | 8 | 1.3 | 6 |
| 1 | 2026-08-19..2026-08-25 | 7 | 10,328 | 5 | 0.7 | 3 |
| 2 | 2026-08-26..2026-09-01 | 7 | 20,260 | 4 | 0.6 | 2 |
| 3 | 2026-09-02..2026-09-08 | 7 | 8,385 | 4 | 0.6 | 2 |
| 4 | 2026-09-09..2026-09-15 | 7 | 7,241 | 2 | 0.3 | 1 |
| 5 | 2026-09-16..2026-09-22 | 7 | 6,600 | 3 | 0.4 | 2 |
| 6 | 2026-09-23..2026-09-29 | 7 | 8,998 | 2 | 0.3 | 2 |
| 7 | 2026-09-30..2026-10-06 | 7 | 7,765 | 11 | 1.6 | 9 |
| 8 | 2026-10-07..2026-10-13 | 7 | 9,652 | 4 | 0.6 | 3 |
| 9 | 2026-10-14..2026-10-20 | 7 | 9,009 | 27 | 3.9 | 24 |
| 10 | 2026-10-21..2026-10-27 | 7 | 6,806 | 13 | 1.9 | 12 |
| 11 | 2026-10-28..2026-11-03 | 7 | 7,413 | 30 | 4.3 | 28 |
| 12 | 2026-11-04..2026-11-10 | 7 | 9,680 | 32 | 4.6 | 29 |
| 13 | 2026-11-11..2026-11-17 | 7 | 5,494 | 30 | 4.3 | 30 |
| 14 | 2026-11-18..2026-11-24 | 7 | 3,993 | 28 | 4.0 | 25 |
| 15 | 2026-11-25..2026-12-01 | 7 | 5,438 | 35 | 5.0 | 19 |
| 16 | 2026-12-02..2026-12-08 | 7 | 5,265 | 30 | 4.3 | 10 |
| 17 | 2026-12-09..2026-12-15 | 7 | 3,354 | 29 | 4.1 | 11 |
| 18 | 2026-12-16..2026-12-16 | 1 | 595 | 5 | 5.0 | 2 |

Daily MCP requests, least-squares line against day number:
| span | days | mean/day | slope/day | R² |
|---|---|---|---|---|
| full | 126 | 2.4 | 0.042 | 0.4853 |
| weeks_0_5 | 41 | 0.63 | -0.025 | 0.0602 |
| weeks_6_N | 85 | 3.25 | 0.052 | 0.373 |

## 2. Top 15 declared clients (initialize clientInfo name, else user-agent product)
| client | class | JSON-RPC requests | sources | max bytes | tools/call | OAuth requests | ≤4,096 B |
|---|---|---|---|---|---|---|---|
| Infrawatch | monitor / scorer | 98 | 82 | 196 | 0 | 0 | 100.0% |
| python-httpx | library / SDK | 32 | 20 | 196 | 0 | 0 | 100.0% |
| (browser) | other | 32 | 32 | 196 | 0 | 228 | 100.0% |
| OAI-SearchBot | registry / crawler | 1 | 1 | 196 | 0 | 0 | 100.0% |
| ClaudeBot | assistant / IDE | 1 | 1 | 196 | 0 | 0 | 100.0% |
| Applebot | registry / crawler | 1 | 1 | 196 | 0 | 0 | 100.0% |
| CensysInspect | other | 1 | 1 | 196 | 0 | 0 | 100.0% |

Share of all MCP responses ≤ 4,096 bytes: 100.0% of 166.

Polling:
(none seen)

## 3. JSON-RPC methods
| method | requests |
|---|---|
| initialize | 0 |
| tools/list | 0 |
| tools/call | 0 |
| resources/list | 0 |
| prompts/list | 0 |
| resources/templates/list | 0 |
| notifications/initialized | 0 |
| server/discover | 0 |
| ping | 0 |
| other standard | 0 |
| not in the spec (all) | 0 |

tools/list : tools/call = None : 1.
| tools/call outcome | count |
|---|---|
| top tools/call callers | calls |
|---|---|

Daily 01:02 UTC Go-http-client tools/call: seen on 0 days.

## 4. server/discover against initialize, by month
| month | server/discover | initialize | discover / initialize |
|---|---|---|---|
| top server/discover user agents | requests |
|---|---|

Recurring methods not in the spec (seen on 2+ days):
(none)

## 5. RFC 9728 discovery funnel (distinct sources reaching each step)
| step | sources (any) | of those, also made an MCP request | share of step 1 |
|---|---|---|---|
| 1 /mcp request | 232 | 232 | 100.0% |
| 3 authorization-server metadata | 12 | 2 | 0.9% |
| 4 client registration | 51 | 6 | 2.6% |
| 5 authorize | 4 | 3 | 1.3% |
| 6 token | 6 | 1 | 0.4% |

GET to the POST-only MCP endpoint answered 405: 0.
| month | GET 405 |
|---|---|
| user agent | GET 405 | sources |
|---|---|---|

node: 0, Bun: 0.

## 6. User-agent dispersion and hostile requests
Sources wearing 2+ different vendor identities (crawler, scanner or client names): 92.
| identities | sources |
|---|---|
| 2 | 27 |
| 3 | 12 |
| 4 | 5 |
| 5 | 3 |
| 6+ | 45 |
| identity combination (first 4) | sources |
|---|---|
| amazonbot + applebot + baiduspider + bingbot | 15 |
| amazonbot + applebot + bun + bytespider | 10 |
| amazonbot + chatgpt-user + claudebot + gptbot | 6 |
| amazonbot + applebot + baiduspider + bytespider | 5 |
| bun + googlebot | 5 |
| bun + go-http-client | 4 |
| curl + go-http-client | 3 |
| amazonbot + anthropic-ai + applebot + bytespider | 3 |
| curl + googlebot + python-requests | 3 |
| chatgpt-user + googlebot | 3 |

Hostile requests by class:
| class | requests | per day after listing | sources |
|---|---|---|---|
| env_secrets | 66991 | 300.37 | 2912 |
| vite_devserver | 3218 | 20.37 | 110 |
| cve_2026_39364 | 783 | 5.45 | 48 |
| traversal | 3938 | 21.11 | 121 |
| wordpress | 22096 | 105.18 | 1229 |
| php_probe | 10606 | 26.74 | 869 |
| admin_infra | 3477 | 15.39 | 608 |
| backup_dump | 16086 | 28.56 | 447 |

Sources sending any hostile request: 4,581.
| hostile user agent | requests |
|---|---|
| (browser) | 101134 |
| CCBot | 1271 |
| Go-http-client | 1006 |
| ChatGPT-User | 885 |
| crusader-worker | 878 |
| (none) | 857 |
| Googlebot | 792 |
| Claude-User | 739 |
| libredtail-http | 705 |
| python-httpx | 690 |

MCP-shaped requests to paths this server never served (blind probes): 397 from 232 sources.
| month | blind probes |
|---|---|
| 2026-03 | 12 |
| 2026-04 | 14 |
| 2026-05 | 18 |
| 2026-06 | 19 |
| 2026-07 | 23 |
| 2026-08 | 25 |
| 2026-09 | 11 |
| 2026-10 | 72 |
| 2026-11 | 133 |
| 2026-12 | 70 |
| probe user agent | requests |
|---|---|
| Infrawatch | 210 |
| python-httpx | 140 |
| (browser) | 42 |
| OAI-SearchBot | 1 |
| ClaudeBot | 1 |
| Applebot | 1 |
| TLM-Audit-Scanner | 1 |
| CensysInspect | 1 |

## 7. Requests per day by class and month (compare with the other server)
| class | 2026-03 | 2026-04 | 2026-05 | 2026-06 | 2026-07 | 2026-08 | 2026-09 | 2026-10 | 2026-11 | 2026-12 | sources |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mcp_endpoint | 0.44 | 0.47 | 0.58 | 0.63 | 0.74 | 0.81 | 0.37 | 2.32 | 4.43 | 4.38 | 232 |
| post_mcp | 0.22 | 0.23 | 0.26 | 0.3 | 0.39 | 0.26 | 0.2 | 0.68 | 0.57 | 0.81 | 68 |
| oauth_discovery | 0.0 | 0.03 | 0.03 | 0.07 | 0.16 | 0.1 | 0.0 | 0.0 | 0.13 | 0.06 | 12 |
| agent_discovery | 0.15 | 0.1 | 0.1 | 0.47 | 0.52 | 0.81 | 0.63 | 0.61 | 0.7 | 1.0 | 101 |
| env_secrets | 98.85 | 92.93 | 204.06 | 270.0 | 136.35 | 373.61 | 358.47 | 293.52 | 291.27 | 169.25 | 2912 |
| vite_devserver | 0.15 | 0.7 | 1.81 | 0.87 | 4.68 | 38.1 | 34.87 | 17.03 | 3.2 | 7.19 | 110 |
| cve_2026_39364 | 0.0 | 0.0 | 0.0 | 0.0 | 0.06 | 6.52 | 5.5 | 12.68 | 0.7 | 0.0 | 48 |
| traversal | 0.41 | 0.33 | 1.1 | 6.3 | 31.55 | 22.68 | 14.63 | 26.32 | 6.83 | 34.56 | 121 |
| wordpress | 69.11 | 21.7 | 25.35 | 23.4 | 122.74 | 175.0 | 115.8 | 97.9 | 68.43 | 18.69 | 1229 |
| php_probe | 24.89 | 12.57 | 74.13 | 39.8 | 25.19 | 76.81 | 31.57 | 30.35 | 28.93 | 9.19 | 869 |
| admin_infra | 2.26 | 3.37 | 9.0 | 8.5 | 22.48 | 26.55 | 13.0 | 5.97 | 9.93 | 24.25 | 608 |
| backup_dump | 2.93 | 37.3 | 49.0 | 13.1 | 250.19 | 72.97 | 42.3 | 23.19 | 14.67 | 33.12 | 447 |
