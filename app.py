import streamlit as st
import os
from backend import create_lyric_file # Import the function we wrote above

st.title("🎵 Indian Song to LRC Generator")
st.write("Upload a song (Telugu, Tamil, Hindi, etc.) and get synchronized English lyrics.")

uploaded_file = st.file_uploader("Choose an MP3 file", type=["mp3"])

if uploaded_file is not None:
    # Save the uploaded file temporarily
    with open("temp_audio.mp3", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.audio("temp_audio.mp3")
    
    if st.button("Generate Lyrics"):
        with st.spinner('AI is listening and generating timestamps... this takes a minute...'):
            try:
                lrc_file = create_lyric_file("temp_audio.mp3")
                
                # Display lyrics preview
                with open(lrc_file, "r") as f:
                    lyrics_content = f.read()
                
                st.text_area("LRC Preview", lyrics_content, height=200)
                
                # Download button
                st.download_button(
                    label="Download LRC File",
                    data=lyrics_content,
                    file_name="generated_lyrics.lrc",
                    mime="text/plain"
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")