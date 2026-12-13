                "시스템": "⑤ 교육 및 연구",
                "예산": f"{sim['budgets']['education']}억",
                "핵심 지표 1": f"접근성 {m['education']['access']}%",
                "핵심 지표 2": f"과밀도 {m['education']['crowding']}%",
                "핵심 지표 3": f"교육수준 {m['education']['edu_level']}점",
                "상태": "🟢 양호" if m["education"]["crowding"] < 75 else "🟡 과밀",
            },
            {
                "시스템": "⑥ 전력 시스템",
                "예산": f"{sim['budgets']['power']}억",
                "핵심 지표 1": f"발전 {m['power']['supply']}",
                "핵심 지표 2": f"수요 {m['power']['demand']}",
                "핵심 지표 3": f"안정성 {m['power']['stability']}%",
                "상태": "🔴 정전경보" if m["power"]["blackout"] else "🟢 안정",
            },
            {
                "시스템": "⑦ 상하수도 시스템",
                "예산": f"{sim['budgets']['water']}억",
                "핵심 지표 1": f"공급 {m['water']['supply']}",
                "핵심 지표 2": f"소비 {m['water']['demand']}",
                "핵심 지표 3": f"하수처리 {m['water']['treatment_rate']}%",
                "상태": "🔴 단수경보" if m["water"]["outage"] else "🟢 정상",
            },
            {
                "시스템": "⑧ 환경 및 폐기물",
                "예산": f"{sim['budgets']['environment']}억",
                "핵심 지표 1": f"폐기물 {m['environment']['waste_rate']}%",
                "핵심 지표 2": f"대기오염 {m['environment']['air_pollution']}%",
                "핵심 지표 3": f"녹지 {m['environment']['green_ratio']}%",
                "상태": "🟢 쾌적" if m["environment"]["air_pollution"] < 60 else "🔴 오염주의",
            },
        ]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    with t2_right:
        hist_df = pd.DataFrame(sim["history"]).set_index("year")
        st.markdown("**📈 연도별 GDP(조원) & 시민 행복도(%) 추이**")
        st.line_chart(hist_df[["gdp", "happiness"]], height=260)

with tab3:
    t3_left, t3_right = st.columns([1.3, 1.3])
    with t3_left:
        st.markdown("##### 🤖 AI 수석 보좌관 병목 진단 & 원클릭 예산 프리셋")
        alerts = []
        if m["power"]["blackout"] or m["power"]["stability"] < 82:
            alerts.append(("🔴 ⑥ 전력 시스템 과부하 위험", f"전력 수요({m['power']['demand']})가 발전량({m['power']['supply']})에 육박합니다. 정전 시 GDP가 9% 감소하므로 전력 예산을 증액하세요."))
        if m["water"]["outage"] or m["water"]["treatment_rate"] < 80:
            alerts.append(("🔴 ⑦ 상하수도 수급·하수처리 경고", f"하수처리율({m['water']['treatment_rate']}%) 방어를 위해 상하수도 및 환경 예산을 확충하세요."))
        if pol > 58:
            alerts.append(("🟡 ⑧ 대기오염 심화 및 지가 하락", f"대기오염도({pol}%)가 높아 도심 입찰지대와 행복도를 낮추고 있습니다."))
        if m["transport"]["congestion"] > 65:
            alerts.append(("🟡 ② 광폭 간선도로 정체 심화", f"혼잡도 {m['transport']['congestion']}%, 통근시간 {m['transport']['commute_min']}분입니다. 대중교통 투자가 시급합니다."))
        if not alerts:
            alerts.append(("🟢 8대 운영 시스템 균형 달성", f"현재 전력({m['power']['stability']}%), 하수처리({m['water']['treatment_rate']}%), 경제 성장(GDP {sim['gdp']:.2f}조)이 조화롭게 유지되고 있습니다."))

        for title, msg in alerts:
            st.markdown(
                f"<div class='sub-card'><b style='color:#0F172A;'>{title}</b><div style='font-size:12px;color:#334155;margin-top:4px;'>{msg}</div></div>",
                unsafe_allow_html=True,
            )

        p_c1, p_c2 = st.columns(2)
        with p_c1:
            if st.button("⚖️ 8대 시스템 균형 성장 프리셋", use_container_width=True):
                sim["budgets"] = {
                    "economy": 24, "transport": 22, "healthcare": 20, "safety": 20,
                    "education": 22, "power": 24, "water": 20, "environment": 22,
                }
                sim["income_tax"], sim["corp_tax"] = 18, 19
                st.rerun()
        with p_c2:
            if st.button("🌱 친환경·R&D 고도화 프리셋", use_container_width=True):
                sim["budgets"] = {
                    "economy": 22, "transport": 24, "healthcare": 21, "safety": 19,
                    "education": 27, "power": 25, "water": 22, "environment": 29,
                }
                sim["income_tax"], sim["corp_tax"] = 19, 18
                st.rerun()

    with t3_right:
        st.markdown("##### ⚡ 효원시 돌발 이벤트 타임라인 로그")
        for log in sim["event_logs"][:6]:
            tag_col = "#059669" if log["type"] == "good" else ("#E11D48" if log["type"] == "danger" else "#D97706")
            st.markdown(
                f'<div class="sub-card" style="border-left: 3.5px solid {tag_col};">'
                f'<div style="display:flex;justify-content:space-between;font-size:12.5px;font-weight:700;">'
                f'<span style="color:#0F172A;">[{log["year"]}년] {log["title"]}</span>'
                f'<span style="color:{tag_col};font-family:monospace;font-size:11px;">{log["impact_str"]}</span>'
                f"</div></div>",
                unsafe_allow_html=True,
            )

with tab4:
    scenarios = {
        "1. 기업·산업 부양 중심 고성장 시나리오": (0.36, -0.2, 2.4, "경제·전력·교통 투자를 극대화해 GDP와 일자리를 빠르게 늘리지만 환경오염 관리가 핵심 과제가 됩니다."),
        "2. 환경·상하수도·녹지 집중 친환경 시나리오": (0.16, 1.7, -2.6, "환경·상하수도·생태공원을 대폭 확충하여 대기오염을 낮추고 시민 정주 행복도를 끌어올립니다."),
        "3. 교육·R&D·의료·치안 균형 복지 시나리오": (0.28, 1.9, -0.7, "총요소생산성(A)과 사회안전망을 동시에 강화해 불평등(지니계수) 완화와 중장기 성장을 달성합니다."),
        "4. 광폭 교통망·스마트 전력 인프라 확충 시나리오": (0.24, 1.1, -0.9, "광역 급행 교통망과 전력 예비율을 선제 확보해 정전 리스크와 통근 병목을 해소합니다."),
    }
    chosen_sc = st.selectbox("비교할 10년 정책 시나리오를 선택하세요", list(scenarios.keys()))
    gdp_s, hap_s, pol_s, sc_desc = scenarios[chosen_sc]
    st.caption(sc_desc)

    proj_rows = []
    for y in range(11):
        proj_rows.append(
            {
                "연도": f"{sim['year'] + y}년",
                "예상 행복도(%)": max(20, min(98, round(sim["happiness"] + hap_s * y))),
                "예상 환경오염도(%)": max(10, min(95, round(pol + pol_s * y))),
                "예상 GDP(×10조 스케일)": round((sim["gdp"] + gdp_s * y) * 10, 1),
            }
        )
    proj_df = pd.DataFrame(proj_rows).set_index("연도")
    st.line_chart(proj_df, height=250)

# =====================================================================
# 10. 자율 시뮬레이션(Auto-Run) 자동 루프 트리거
# =====================================================================
if sim["auto_run"]:
    time.sleep(float(sim["auto_interval"]))
    advance_turn(is_auto=True)
    st.rerun()

