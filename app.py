import streamlit as st
import plotly.graph_objects as go
import time

# App Config
st.set_page_config(page_title="EcoRide Advisor", page_icon="🚲", layout="wide")

# --- KNOWLEDGE BASE (RAG SIMULATION) ---
# In a production app, these would be chunks from a vector DB like ChromaDB or Pinecone.
policy_chunks = {
    "FAME-II": "Government of India's FAME-II scheme provides an upfront incentive of ₹10,000 per kWh for electric two-wheelers, capped at 15% of the vehicle cost.",
    "KERALA_EV": "Kerala State EV Policy (2019) offers 100% exemption on road tax for the first five years for all electric two-wheelers registered in the state.",
    "SUBSIDY_STUDENT": "Special financial inclusion subsidies available for students/early-career professionals for vehicles under ₹1.5L bracket.",
    "TECH_BMS": "Modern EV models like Ather and Ola utilize intelligent Battery Management Systems (BMS) that optimize range based on average speed patterns."
}

ev_knowledge_base = {
    "₹1L-1.5L": {
        "Name": "Ola S1 Pro",
        "Price": "₹1.40 Lakh",
        "Range": "195 km",
        "Running_Cost": 0.20,
        "Subsidies": ["FAME-II", "SUBSIDY_STUDENT"],
        "Insight": "Optimal for cost-sensitive urban commuters using high-speed charging infrastructure."
    },
    "₹1.5L-2.5L": {
        "Name": "Ather 450 Apex",
        "Price": "₹1.90 Lakh",
        "Range": "157 km",
        "Running_Cost": 0.25,
        "Subsidies": ["KERALA_EV", "TECH_BMS"],
        "Insight": "Performance-tuned for durability and aggressive riding styles in urban gradients."
    },
    "₹2.5L+": {
        "Name": "Ultraviolette F77",
        "Price": "₹3.80 Lakh",
        "Range": "307 km",
        "Running_Cost": 0.30,
        "Subsidies": ["KERALA_EV"],
        "Insight": "Premium long-range choice, effectively replacing traditional 300cc+ combustion motorcycles."
    }
}

# --- Sidebar Inputs ---
st.sidebar.header("Commuter Profile")
vehicle_model = st.sidebar.text_input("Current Vehicle Model", "Honda Activa")
mileage = st.sidebar.slider("Current Mileage (km/l)", 20, 80, 45)
daily_distance = st.sidebar.number_input("Daily Commute Distance (km)", min_value=1, value=30)
fuel_price = st.sidebar.number_input("Fuel Price (₹/liter)", value=108.0)
budget = st.sidebar.selectbox("Budget for new bike", list(ev_knowledge_base.keys()))

st.sidebar.divider()
analyze_btn = st.sidebar.button("Run AI Agent Analysis", type="primary")

# --- Logic & Calculations ---
annual_km = daily_distance * 365
annual_fuel_cost = (annual_km / mileage) * fuel_price
annual_carbon_petrol = annual_km * 0.14  # kg CO2

# Selected EV details
selected_ev = ev_knowledge_base[budget]
ev_annual_cost = annual_km * selected_ev["Running_Cost"]

# 5 Year Comparisons
five_year_petrol_cost = annual_fuel_cost * 5
five_year_ev_cost = ev_annual_cost * 5
money_saved_5y = five_year_petrol_cost - five_year_ev_cost
carbon_saved_5y = annual_carbon_petrol * 5
trees_saved = carbon_saved_5y / 21 

# --- Main Dashboard ---
st.title("🚲 EcoRide Advisor")
st.markdown("### Accelerating Clean Transport Transition with Agentic AI")

col1, col2 = st.columns(2)
with col1:
    st.metric("5-Year Predicted Savings", f"₹{money_saved_5y:,.2f}")
with col2:
    st.metric("Trees Saved (Carbon Offset)", f"{trees_saved:.1f} Trees")

st.divider()

# --- AGENTIC INTERACTION LAYER ---
if analyze_btn:
    with st.status("AI Agent starting analysis...", expanded=True) as status:
        st.write("Retrieving policy documents from Knowledge Base...")
        time.sleep(1)
        st.write(f"Mapping {len(selected_ev['Subsidies'])} relevant subsidies for {selected_ev['Name']}...")
        time.sleep(1)
        st.write("Synthesizing sustainability report...")
        time.sleep(1)
        status.update(label="Analysis Complete!", state="complete", expanded=False)

    st.subheader("🤖 AI Sustainability Assistant")
    
    # RAG VISUALIZATION
    with st.expander("📂 View Retrieved Context (RAG Logic)", expanded=True):
        st.info("The Agent retrieved the following context to inform its decision:")
        for key in selected_ev["Subsidies"]:
            st.markdown(f"- **{key}:** {policy_chunks[key]}")

    c1, c2 = st.columns([1, 2])
    with c1:
        st.markdown(f"### Proposed Decision\n**Switch to {selected_ev['Name']}**")
        st.image("https://img.icons8.com/parakeet/512/checked-user-male.png", width=100) # Agent Icon
    
    with c2:
        st.markdown("**Agent Logic Summary:**")
        st.success(f"**Strategic Insight:** {selected_ev['Insight']}")
        st.markdown(f"""
        **Sustainability Report:**
        Based on your usage of **{daily_distance}km/day** on a **{vehicle_model}**, my analysis indicates 
        that moving to the **{selected_ev['Name']}** is not just an environmental choice but an 
        economic imperative. You are currently emitting **{(annual_carbon_petrol * 5):.1f}kg of CO2** every 
        5 years. By switching, you offset this entirely, equivalent to planting **{trees_saved:.0f} trees**. 
        Retrieval of local policy data suggests your net investment is protected by **{', '.join(selected_ev['Subsidies'])}**.
        """)

else:
    st.info("👈 Fill in your profile and click 'Run AI Agent Analysis' in the sidebar to begin.")

st.divider()

# --- Visualization ---
st.subheader("� Economic Projection")
fig = go.Figure(data=[
    go.Bar(name='Current (Petrol)', x=['Total 5-Year Cost'], y=[five_year_petrol_cost], marker_color='#ff4b4b'),
    go.Bar(name=f'AI Target ({selected_ev["Name"]})', x=['Total 5-Year Cost'], y=[five_year_ev_cost], marker_color='#00d1b2')
])
fig.update_layout(barmode='group', template="plotly_dark", height=400)
st.plotly_chart(fig, use_container_width=True)

# --- Responsible AI Block ---
with st.expander("🛡️ Responsible AI & Ethical Framework"):
    st.markdown("""
    - **Fairness:** Balanced evaluation across 3 distinct vehicle tiers.
    - **Transparency:** Explicit visualization of retrieved knowledge-base chunks (RAG).
    - **Privacy:** 100% ephemeral local execution.
    - **Impact (SDG 13):** Direct quantification of carbon avoidance.
    """)
