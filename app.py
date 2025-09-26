import streamlit as st
import json
from knowledge_base import knowledge
st.set_page_config(
    page_title='BioDecode',
    page_icon="✨",
    layout='wide'
)
st.title("BioDecode")
st.subheader("Your blood report simplified with India-specific, multilingual health advice.")
st.write("-------")
language=st.selectbox(
    "Choose Language / भाषा चुनें",
    ("English", "हिन्दी")
)
lang_code= 'en'
if language=="हिन्दी":
    lang_code='hi'

st.write("")

#input
st.header(knowledge["header_1"][lang_code])
uploaded_file=st.file_uploader(
    knowledge["uploader_label"][lang_code],
    type=["pdf","png","jpg"]
)
st.subheader(knowledge["questionnaire_title"][lang_code])
diet_choice = st.radio(
    knowledge["diet_question"][lang_code],
    (
        knowledge["diet_option_1"][lang_code],
        knowledge["diet_option_2"][lang_code],
        knowledge["diet_option_3"][lang_code]
    )
)
st.write('*')
#results
st.header(knowledge["results_header"][lang_code])
if uploaded_file is not None:
    try:
        with open('report_data.json','r',encoding='utf-8') as f:
            report_data = json.load(f)
        st.success(knowledge["success_message"][lang_code])
    except FileNotFoundError:
        st.error("Error: The 'report_data.json' file was not found. Please make sure it's in the same folder as app.py.")

    for biomarker in report_data['biomarkers']['Comprehensive blood report']:
        name_key = biomarker['name']
        value = biomarker['value']
        unit = biomarker['unit']
        status = biomarker['status']

        # Use the display_name from the knowledge base for the subheader
        display_name = knowledge[name_key]['display_name'][lang_code]
        st.subheader(display_name)
        metric_col, explanation_col = st.columns([1, 2])

        with metric_col:
            if status == "Low":
                st.metric(label=knowledge["metric_your_value"][lang_code], value=f"{value} {unit}", delta=knowledge["status_low"][lang_code], delta_color="inverse")
            elif status == "High":
                st.metric(label=knowledge["metric_your_value"][lang_code], value=f"{value} {unit}", delta=knowledge["status_high"][lang_code], delta_color="inverse")
            elif status == "High LDL and Low HDL":
                st.metric(label=knowledge["metric_your_value"][lang_code], value=f"LDL: {value['ldl']} {unit}, HDL: {value['hdl']} {unit}", delta=status, delta_color="inverse")
            else: # Normal
                st.metric(label=knowledge["metric_your_value"][lang_code], value=f"{value} {unit}", delta=knowledge["status_normal"][lang_code], delta_color="normal")
        
        with explanation_col:
            # Display the simple explanation in a clickable expander
            with st.expander(f"{knowledge['expander_what_is'][lang_code]} {display_name}?"):
                st.write(knowledge[name_key]['explanation'][lang_code])
            
            recommendation_text = ""
            
            if status == "Low":
                if diet_choice == knowledge["diet_option_1"][lang_code]:
                    if 'vegetarian' in knowledge[name_key]['india_specific_recommendations'] and 'low' in knowledge[name_key]['india_specific_recommendations']['vegetarian']:
                        recommendation_text = knowledge[name_key]['india_specific_recommendations']['vegetarian']['low'][lang_code]
                elif diet_choice == knowledge["diet_option_2"][lang_code]:
                    if 'non_vegetarian' in knowledge[name_key]['india_specific_recommendations'] and 'low' in knowledge[name_key]['india_specific_recommendations']['non_vegetarian']:
                        recommendation_text = knowledge[name_key]['india_specific_recommendations']['non_vegetarian']['low'][lang_code]
                elif diet_choice == knowledge["diet_option_3"][lang_code]:
                    if 'seafood' in knowledge[name_key]['india_specific_recommendations'] and 'low' in knowledge[name_key]['india_specific_recommendations']['seafood']:
                        recommendation_text = knowledge[name_key]['india_specific_recommendations']['seafood']['low'][lang_code]
            
            elif status == "High":
                if diet_choice == knowledge["diet_option_1"][lang_code]:
                    if 'vegetarian' in knowledge[name_key]['india_specific_recommendations'] and 'high' in knowledge[name_key]['india_specific_recommendations']['vegetarian']:
                        recommendation_text = knowledge[name_key]['india_specific_recommendations']['vegetarian']['high'][lang_code]
                elif diet_choice == knowledge["diet_option_2"][lang_code]:
                    if 'non_vegetarian' in knowledge[name_key]['india_specific_recommendations'] and 'high' in knowledge[name_key]['india_specific_recommendations']['non_vegetarian']:
                        recommendation_text = knowledge[name_key]['india_specific_recommendations']['non_vegetarian']['high'][lang_code]
                elif diet_choice == knowledge["diet_option_3"][lang_code]:
                    if 'seafood' in knowledge[name_key]['india_specific_recommendations'] and 'high' in knowledge[name_key]['india_specific_recommendations']['seafood']:
                        recommendation_text = knowledge[name_key]['india_specific_recommendations']['seafood']['high'][lang_code]
            
            elif status == "High LDL and Low HDL":
                if diet_choice == knowledge["diet_option_1"][lang_code]:
                    recommendation_text = knowledge[name_key]['india_specific_recommendations']['vegetarian']['high_ldl'][lang_code] + "\n" + knowledge[name_key]['india_specific_recommendations']['vegetarian']['low_hdl'][lang_code]
                elif diet_choice == knowledge["diet_option_2"][lang_code]:
                    recommendation_text = knowledge[name_key]['india_specific_recommendations']['non_vegetarian']['high_ldl'][lang_code] + "\n" + knowledge[name_key]['india_specific_recommendations']['non_vegetarian']['low_hdl'][lang_code]
                elif diet_choice == knowledge["diet_option_3"][lang_code]:
                    recommendation_text = knowledge[name_key]['india_specific_recommendations']['seafood']['mixed'][lang_code]
            
            if recommendation_text:
                st.subheader(knowledge["recommendation_title"][lang_code])
                st.info(recommendation_text)
            else:
                st.subheader(knowledge["recommendation_title"][lang_code])
                st.info(knowledge["normal"][lang_code])

else:
    st.info(knowledge["upload_prompt"][lang_code])

st.write("---")
st.subheader(knowledge["disclaimer_header"][lang_code])
st.caption(knowledge["disclaimer_text"][lang_code])


