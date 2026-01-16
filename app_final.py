import streamlit as st
from datetime import datetime
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# -------------------------------
# Session State Initialization
# -------------------------------
for key in ["saved_scenarios", "selected_waste", "quantity", "show_compare", "show_community"]:
    if key not in st.session_state:
        if key == "saved_scenarios":
            st.session_state[key] = []
        elif key == "selected_waste":
            st.session_state[key] = None
        elif key == "quantity":
            st.session_state[key] = 1
        else:
            st.session_state[key] = False

# -------------------------------
# Page Setup
# -------------------------------
st.set_page_config(page_title="Trash to Treasure", layout="wide", initial_sidebar_state="expanded")
st.title("♻️ Converting Trash to Treasure")
st.markdown("A professional circular economy dashboard that transforms waste into value. 🚀")

# -------------------------------
# Waste Database with Global Stats
# -------------------------------
waste_data = {
    "Plastic Bottles": {"product": "Eco-Bricks", "value": 25, "cost": 10, "co2_saved": 1.2,
                        "image": "https://housing.com/news/wp-content/uploads/2023/04/Eco-bricks-Meaning-importance-and-how-to-make-them-f.jpg",
                        "demand": "High", "global_waste_tonnes": 8000000, "market_trend": [20,22,25,30,35],
                        "locations": ["Delhi","Mumbai","Bangalore"]},
    "Old Clothes": {"product": "Reusable Bags", "value": 150, "cost": 60, "co2_saved": 3.5,
                    "image": "https://m.media-amazon.com/images/I/91PErD+iFvL._AC_.jpg", "demand": "Medium",
                    "global_waste_tonnes": 2400000, "market_trend": [50,55,60,70,80],
                    "locations": ["Chennai","Kolkata","Hyderabad"]},
    "Paper Waste": {"product": "Recycled Notebooks", "value": 40, "cost": 15, "co2_saved": 0.8,
                    "image": "https://www.sustainablejungle.com/wp-content/uploads/2024/09/Image-by-White-Dragon-Paper-sustainable-notebooks-2.jpg",
                    "demand": "High", "global_waste_tonnes": 4000000, "market_trend": [10,12,15,18,20],
                    "locations": ["Pune","Ahmedabad","Jaipur"]},
    "Glass Bottles": {"product": "Decor Lamps", "value": 300, "cost": 120, "co2_saved": 2.1,
                      "image": "https://i.pinimg.com/originals/2d/33/1e/2d331e9d3bf070545a1c12ba164ec5e3.jpg",
                      "demand": "Medium", "global_waste_tonnes": 1200000, "market_trend": [5,6,7,8,10],
                      "locations": ["Lucknow","Bhubaneswar","Chandigarh"]},
    "Organic Waste": {"product": "Compost Fertilizer", "value": 20, "cost": 5, "co2_saved": 4.0,
                      "image": "https://5.imimg.com/data5/SELLER/Default/2021/3/DR/KR/FH/78080012/organic-compost-fertilizer-1--1000x1000.jpg",
                      "demand": "Very High", "global_waste_tonnes": 10000000, "market_trend": [15,18,20,25,30],
                      "locations": ["Kanpur","Nagpur","Indore"]}
}

# -------------------------------
# Sidebar: Dark Mode / AI Recommendations
# -------------------------------

st.sidebar.markdown("### 🔮 AI Smart Suggestions")
st.sidebar.info("Future feature: AI can suggest the most profitable waste type based on past scenarios.")
ai_suggestion_placeholder = st.sidebar.empty()
ai_suggestion_placeholder.info("💡 Tip: Plastic Bottles currently give high CO₂ impact per kg.")
# Sidebar Header
st.sidebar.markdown("## ♻️ Trash to Treasure Dashboard")

# AI Suggestions
with st.sidebar.expander("🔮 AI Smart Suggestions", expanded=True):
    st.info("💡 Tip: Plastic Bottles currently give high CO₂ impact per kg.")

# Waste Selection Quick Access
with st.sidebar.expander("♻️ Quick Waste Selection"):
    for waste in waste_data.keys():
        if st.button(f"{waste}"):
            st.session_state.selected_waste = waste
            st.session_state.show_compare = False
            st.session_state.show_community = False
st.sidebar.markdown("### 🌍 Global Waste Insights")
top_co2 = max(waste_data.items(), key=lambda x: x[1]["co2_saved"])
top_profit = max(waste_data.items(), key=lambda x: x[1]["value"] - x[1]["cost"])
st.sidebar.info(f"💡 Highest CO₂ Impact: {top_co2[0]} ({top_co2[1]['co2_saved']} kg per kg)")
st.sidebar.info(f"💰 Highest Profit Potential: {top_profit[0]} (₹{top_profit[1]['value'] - top_profit[1]['cost']} per kg)")
if st.session_state.selected_waste:
    data = waste_data[st.session_state.selected_waste]
    with st.sidebar.expander("⚡ Quick Simulator", expanded=True):
        sim_qty = st.slider("Quantity (kg)", 1, 500, value=st.session_state.quantity)
        sim_price = st.number_input("Product Price (₹)", value=data["value"])
        sim_demand = st.slider("Demand Factor", 0.5, 2.0, 1.0)
        sim_revenue = sim_qty * sim_price * sim_demand
        sim_profit = sim_revenue - sim_qty * data["cost"]
        sim_co2 = data["co2_saved"] * sim_qty
        sim_roi = round((sim_profit / (data["cost"]*sim_qty*5))*100,2) if sim_qty>0 else 0
        st.metric("Projected Profit", f"₹{sim_profit}")
        st.metric("Projected CO₂ Saved", f"{sim_co2} kg")
        st.metric("Projected ROI", f"{sim_roi}%")
st.sidebar.markdown("### 📚 Resources & Guides")

st.sidebar.markdown("[Circular Economy Overview ♻️](https://ellenmacarthurfoundation.org/topics/circular-economy-introduction/overview)")
st.sidebar.markdown("[Learn About CO₂ Impact 🌍](https://www.epa.gov/ghgemissions/overview-greenhouse-gases)")



# -------------------------------
# Tabs (Horizontal Navigation)
# -------------------------------
tabs = st.tabs(["Waste Selection", "Upcycling Result", "Business Model", "Smart Actions", 
                "Reports & CSV", "Analytics Dashboard", "Advanced Visualization", "Scenario Simulator"])

# -------------------------------
# Tab 1: Waste Selection
# -------------------------------
with tabs[0]:
    st.header("Select Waste Material")
    waste_type = st.selectbox("Waste Type", waste_data.keys(),
                              index=list(waste_data.keys()).index(st.session_state.selected_waste)
                              if st.session_state.selected_waste else 0)
    quantity = st.number_input("Quantity (kg)", min_value=1, step=1,
                               value=st.session_state.quantity)
    st.session_state.selected_waste = waste_type
    st.session_state.quantity = quantity

    data = waste_data[waste_type]
    st.image(data["image"], caption=data["product"], width=250)
    st.write(f"📦 Product: **{data['product']}**")
    st.write(f"📦 Market Demand: **{data['demand']}**")
    st.write(f"🌍 Global Waste: {data['global_waste_tonnes']:,} tonnes/year")
    st.line_chart(data["market_trend"], height=150, width=500)

# -------------------------------
# Common Calculations
# -------------------------------
if st.session_state.selected_waste:
    data = waste_data[st.session_state.selected_waste]
    quantity = st.session_state.quantity
    revenue = data["value"] * quantity
    production_cost = data["cost"] * quantity
    profit = revenue - production_cost
    co2_saved = round(data["co2_saved"] * quantity, 2)
    trees_saved = round(co2_saved / 21, 2)
    landfill_saved = round(quantity * 0.8, 2)
    impact_score = round((co2_saved + profit / 50), 2)
    break_even_qty = data["cost"] / max(data["value"] - data["cost"], 1)
    initial_investment = production_cost * 5
    roi = round((profit / initial_investment) * 100, 2) if initial_investment > 0 else 0
    profit_margin = round((profit / revenue)*100,2)

# -------------------------------
# Tab 2: Upcycling Result
# -------------------------------
with tabs[1]:
    if st.session_state.selected_waste:
        st.header("Upcycling Result")
        col1, col2, col3 = st.columns(3)
        col1.metric("Profit", f"₹{profit}", f"{profit_margin}%")
        col2.metric("Revenue", f"₹{revenue}")
        col3.metric("CO₂ Saved", f"{co2_saved} kg")
        st.write(f"🌳 Trees Saved: {trees_saved}")
        st.write(f"🗑️ Landfill Waste Avoided: {landfill_saved} kg")
        st.subheader("📈 Revenue & Profit Chart")
        st.bar_chart({"Revenue": revenue, "Profit": profit, "CO₂ Saved": co2_saved})

        # CO2 equivalencies
        st.subheader("🌱 Environmental Equivalencies")
        cars_equiv = round(co2_saved / 4.6, 2)  # average car CO2 per year ~4.6 tons
        energy_saved = round(co2_saved * 2.5, 2)  # placeholder conversion
        water_saved = round(co2_saved * 100, 2)  # placeholder
        st.write(f"🚗 Cars CO₂ Avoided: {cars_equiv}")
        st.write(f"⚡ Energy Saved: {energy_saved} kWh")
        st.write(f"💧 Water Saved: {water_saved} liters")

# -------------------------------
# Tab 3: Business Model
# -------------------------------
with tabs[2]:
    if st.session_state.selected_waste:
        st.subheader("📊 Business Model Analysis")
        if quantity < 10:
            scale = "Small-scale (Household)"
        elif quantity < 50:
            scale = "Medium-scale (Community)"
        else:
            scale = "Large-scale (Enterprise)"
        st.write(f"🏭 Suggested Scale: **{scale}**")
        st.write(f"📍 Break-even Quantity: {round(break_even_qty,2)} kg")
        st.write(f"💹 Profit Margin: {profit_margin}%")
        st.write(f"📊 ROI: {roi}%")
        if profit > 0:
            st.success("✔ Profitable & Sustainable Model")
        else:
            st.error("✖ Loss-Making – Needs Optimization")
        st.progress(min(impact_score / 100,1.0))
        st.write(f"Impact Score: {impact_score}/100")
        st.write("⚠️ Risks: Market price fluctuations, waste availability, logistics costs.")

# -------------------------------
# Tab 4: Smart Actions
# -------------------------------
with tabs[3]:
    if st.session_state.selected_waste:
        st.subheader("⚙️ Actions")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("📌 Save Scenario"):
                st.session_state.saved_scenarios.append({
                    "Waste": st.session_state.selected_waste,
                    "Product": data['product'],
                    "Quantity": quantity,
                    "Profit": profit,
                    "CO2": co2_saved
                })
                st.success("Scenario saved successfully!")

        with col2:
            if st.button("🔄 Compare Other Waste"):
                st.session_state.show_compare = True

        with col3:
            if st.button("🏘️ Community Impact"):
                st.session_state.show_community = True

        # Saved scenarios
        if st.session_state.saved_scenarios:
            st.subheader("📁 Saved Scenarios")
            df_saved = pd.DataFrame(st.session_state.saved_scenarios)
            st.dataframe(df_saved)

        # Comparison
        if st.session_state.show_compare:
            st.subheader("🔍 Compare with Another Waste Type")
            compare_waste = st.selectbox(
                "Select waste to compare",
                [w for w in waste_data.keys() if w != st.session_state.selected_waste]
            )
            compare_data = waste_data[compare_waste]
            compare_profit = (compare_data["value"] - compare_data["cost"])*quantity
            compare_co2 = compare_data["co2_saved"]*quantity
            st.dataframe(pd.DataFrame([
                {"Waste": st.session_state.selected_waste, "Profit": profit, "CO₂": co2_saved},
                {"Waste": compare_waste, "Profit": compare_profit, "CO₂": compare_co2}
            ]).style.highlight_max(subset=["Profit","CO₂"], color="lightgreen"))

        # Community-level impact
        if st.session_state.show_community:
            st.subheader("🏘️ Community-Level Impact (100 Households)")
            community_qty = quantity*100
            community_profit = profit*100
            community_co2 = co2_saved*100
            st.write(f"🏠 Waste Processed: {community_qty} kg")
            st.write(f"💰 Community Profit: ₹{community_profit}")
            st.write(f"🌍 CO₂ Reduced: {community_co2} kg")
            if community_profit > 50000:
                st.success("🌱 High-Impact Sustainable Community Model")

# -------------------------------
# Tab 5: Reports & CSV
# -------------------------------
with tabs[4]:
    if st.session_state.selected_waste:
        st.header("📥 Reports & CSV")
        report = f"""
TRASH TO TREASURE

Date: {datetime.now().strftime('%d-%m-%Y')}
Waste Type: {st.session_state.selected_waste}
Product Created: {data['product']}
Market Demand: {data['demand']}
Quantity Processed: {quantity} kg

Economic Analysis:
Revenue: ₹{revenue}
Production Cost: ₹{production_cost}
Profit: ₹{profit}
Break-even Quantity: {round(break_even_qty,2)} kg
Profit Margin: {profit_margin}%
ROI: {roi}%

Environmental Impact:
CO₂ Reduced: {co2_saved} kg
Trees Saved: {trees_saved}
Landfill Avoided: {landfill_saved} kg

Conclusion:
This prototype demonstrates a professional circular economy model.
"""
        st.download_button("📄 Download Project Report", data=report, file_name="trash_to_treasure_report.txt", mime="text/plain")

        csv_data = f"""Date,Waste Type,Product,Quantity (kg),Revenue,Cost,Profit,CO2 Reduced (kg),Trees Saved,Landfill Avoided (kg),Impact Score,ROI (%)
{datetime.now().strftime('%d-%m-%Y')},{st.session_state.selected_waste},{data['product']},{quantity},{revenue},{production_cost},{profit},{co2_saved},{trees_saved},{landfill_saved},{impact_score},{roi}
"""
        st.download_button("📊 Download CSV Data", data=csv_data, file_name="trash_to_treasure_data.csv", mime="text/csv")

# -------------------------------
# Tab 6: Analytics Dashboard
# -------------------------------
with tabs[5]:
    st.header("📊 Analytics Dashboard")
    if st.session_state.saved_scenarios:
        df = pd.DataFrame(st.session_state.saved_scenarios)
        st.bar_chart(df[["Profit","CO2"]])
        st.write("🌟 Top Scenario:")
        st.write(df.sort_values("Profit", ascending=False).iloc[0])
        
        # Profitability heatmap
        st.subheader("🔥 Profitability Heatmap")
        heatmap_data = df.pivot_table(index="Waste", values="Profit")
        fig = px.imshow(heatmap_data, text_auto=True, color_continuous_scale="Greens")
        st.plotly_chart(fig)
    else:
        st.info("No saved scenarios yet. Save scenarios in 'Smart Actions' tab to visualize analytics.")

# -------------------------------
# Tab 7: Advanced Visualization
# -------------------------------
with tabs[6]:
    st.header("📊 Advanced Visualizations")

    # CO2 Saved Over Time
    st.subheader("CO₂ Saved Over Time (Simulated 12 months)")
    months = [f"Month {i+1}" for i in range(12)]
    co2_monthly = [co2_saved*(i+1)/12 for i in range(12)]
    fig = px.line(x=months, y=co2_monthly, labels={"x":"Month","y":"CO₂ Saved (kg)"})
    st.plotly_chart(fig)

    # Sankey Diagram
    st.subheader("Waste → Product → Revenue Flow")
    fig = go.Figure(data=[go.Sankey(
        node=dict(label=[data["product"], "Revenue", "Profit", "CO₂ Saved"]),
        link=dict(source=[0,0,0], target=[1,2,3], value=[revenue, profit, co2_saved])
    )])
    st.plotly_chart(fig)

    # Geographical Mapping
    st.subheader("Waste Collection Locations")
    locations = data.get("locations", [])
    df_map = pd.DataFrame({"City": locations, "Waste Processed": [quantity]*len(locations)})
    fig = px.scatter_mapbox(df_map, lat=[28.7041,19.0760,12.9716], lon=[77.1025,72.8777,77.5946],
                            size="Waste Processed", hover_name="City", zoom=3, mapbox_style="carto-positron")
    st.plotly_chart(fig)

# -------------------------------
# Tab 8: Scenario Simulator
# -------------------------------
with tabs[7]:
    st.header("⚡ Interactive Scenario Simulator")
    st.subheader("Adjust Parameters & See Real-time Impact")
    sim_quantity = st.slider("Quantity (kg)", 1, 500, value=quantity)
    sim_price = st.number_input("Product Price (₹)", value=data["value"])
    sim_demand_factor = st.slider("Market Demand Factor", 0.5, 2.0, 1.0)
    sim_revenue = sim_price * sim_quantity * sim_demand_factor
    sim_profit = sim_revenue - data["cost"]*sim_quantity
    sim_co2 = data["co2_saved"] * sim_quantity
    sim_roi = round((sim_profit/(data["cost"]*sim_quantity*5))*100,2) if sim_quantity>0 else 0
    st.metric("Projected Profit", f"₹{sim_profit}")
    st.metric("Projected CO₂ Saved", f"{sim_co2} kg")
    st.metric("Projected ROI", f"{sim_roi}%")

# -------------------------------
# Footer
# -------------------------------
st.caption("Circular Economy • Sustainability • Innovation • Professional Prototype")
