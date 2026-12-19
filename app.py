import streamlit as st
import requests
import socket

# Saitin shafin farko (Page Configuration)
st.set_page_config(
    page_title="H-TECH INTELLIGENCE | OSINT & Cyber Tool",
    page_icon="🛡️",
    layout="wide"
)

# Taken shafi (Header)
st.title("🛡️ H-TECH INTELLIGENCE")
st.subheader("Cybersecurity & OSINT Reconnaissance Dashboard")
st.markdown("---")

# Zabin bincike a gefe (Sidebar)
st.sidebar.header("🔍 Zabi Nau'in Bincike")
tool_choice = st.sidebar.radio(
    "Abin da kake son bincikawa:",
    ("Domain & IP Lookup", "IP Geolocation", "Website Security Headers")
)

st.sidebar.markdown("---")
st.sidebar.info("⚠️ **Gargadi:** An yi wannan manhaja ne don ilimi da binciken tsaro na halal kadai.")

# 1. DOMAIN & IP LOOKUP
if tool_choice == "Domain & IP Lookup":
    st.header("🌐 Domain to IP & DNS Recon")
    domain = st.text_input("Shigar da sunan website (misali: google.com):", "")
    
    if st.button("Fara Bincike"):
        if domain:
            try:
                # Cire http/https idan an sanya
                clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
                ip_address = socket.gethostbyname(clean_domain)
                
                st.success(f"An samu nasara! IP Address na **{clean_domain}** shine:")
                st.code(ip_address, language="text")
                
                # Neman karin bayani game da IP din
                res = requests.get(f"http://ip-api.com{ip_address}").json()
                if res.get("status") == "success":
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Kasa (Country)", res.get("country", "N/A"))
                    col2.metric("Birni (City)", res.get("city", "N/A"))
                    col3.metric("Kamfanin Hosting (ISP)", res.get("isp", "N/A"))
            except Exception as e:
                st.error(f"An samu matsala wajen binciken domain din: {e}")
        else:
            st.warning("Da fatan za a shigar da sunan website.")

# 2. IP GEOLOCATION
elif tool_choice == "IP Geolocation":
    st.header("📍 IP Address Intelligence")
    ip_input = st.text_input("Shigar da IP Address (misali: 8.8.8.8):", "")
    
    if st.button("Binciki IP"):
        if ip_input:
            try:
                response = requests.get(f"http://ip-api.com{ip_input}").json()
                if response.get("status") == "success":
                    st.json(response)
                else:
                    st.error("Wannan IP Address din bai yi daidai ba ko kuma na sirri ne (Private IP).")
            except Exception as e:
                st.error(f"Matsalar sadarwa: {e}")
        else:
            st.warning("Shigar da IP Address tukuna.")

# 3. WEBSITE SECURITY HEADERS
elif tool_choice == "Website Security Headers":
    st.header("🔒 HTTP Security Headers Analyzer")
    url_input = st.text_input("Shigar da cikakken link (misali: https://example.com):", "")
    
    if st.button("Duba Tsaron Shafi"):
        if url_input:
            if not url_input.startswith(("http://", "https://")):
                url_input = "https://" + url_input
            try:
                res = requests.get(url_input, timeout=5)
                headers = res.headers
                
                security_headers = [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy"
                ]
                
                st.subheader("Sakamakon Binciken Tsaro:")
                for header in security_headers:
                    if header in headers:
                        st.success(f"✅ **{header}**: Akwai shi (`{headers[header]}`)")
                    else:
                        st.error(f"❌ **{header}**: Babu shi (Yana iya zama barazanar tsaro)")
                        
                with st.expander("Duba dukkan Headers din shafin"):
                    st.json(dict(headers))
            except Exception as e:
                st.error(f"Ba a iya bude shafin ba: {e}")
        else:
            st.warning("Da fatan za a shigar da URL.")
import streamlit as st
import requests
import socket

# Saitin shafin farko (Page Configuration)
st.set_page_config(
    page_title="H-TECH INTELLIGENCE | OSINT & Cyber Tool",
    page_icon="🛡️",
    layout="wide"
)

# Taken shafi (Header)
st.title("🛡️ H-TECH INTELLIGENCE")
st.subheader("Cybersecurity & OSINT Reconnaissance Dashboard")
st.markdown("---")

# Zabin bincike a gefe (Sidebar)
st.sidebar.header("🔍 Zabi Nau'in Bincike")
tool_choice = st.sidebar.radio(
    "Abin da kake son bincikawa:",
    ("Domain & IP Lookup", "IP Geolocation", "Website Security Headers")
)

st.sidebar.markdown("---")
st.sidebar.info("⚠️ **Gargadi:** An yi wannan manhaja ne don ilimi da binciken tsaro na halal kadai.")

# 1. DOMAIN & IP LOOKUP
if tool_choice == "Domain & IP Lookup":
    st.header("🌐 Domain to IP & DNS Recon")
    domain = st.text_input("Shigar da sunan website (misali: google.com):", "")
    
    if st.button("Fara Bincike"):
        if domain:
            try:
                # Cire http/https idan an sanya
                clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
                ip_address = socket.gethostbyname(clean_domain)
                
                st.success(f"An samu nasara! IP Address na **{clean_domain}** shine:")
                st.code(ip_address, language="text")
                
                # Neman karin bayani game da IP din
                res = requests.get(f"http://ip-api.com{ip_address}").json()
                if res.get("status") == "success":
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Kasa (Country)", res.get("country", "N/A"))
                    col2.metric("Birni (City)", res.get("city", "N/A"))
                    col3.metric("Kamfanin Hosting (ISP)", res.get("isp", "N/A"))
            except Exception as e:
                st.error(f"An samu matsala wajen binciken domain din: {e}")
        else:
            st.warning("Da fatan za a shigar da sunan website.")

# 2. IP GEOLOCATION
elif tool_choice == "IP Geolocation":
    st.header("📍 IP Address Intelligence")
    ip_input = st.text_input("Shigar da IP Address (misali: 8.8.8.8):", "")
    
    if st.button("Binciki IP"):
        if ip_input:
            try:
                response = requests.get(f"http://ip-api.com{ip_input}").json()
                if response.get("status") == "success":
                    st.json(response)
                else:
                    st.error("Wannan IP Address din bai yi daidai ba ko kuma na sirri ne (Private IP).")
            except Exception as e:
                st.error(f"Matsalar sadarwa: {e}")
        else:
            st.warning("Shigar da IP Address tukuna.")

# 3. WEBSITE SECURITY HEADERS
elif tool_choice == "Website Security Headers":
    st.header("🔒 HTTP Security Headers Analyzer")
    url_input = st.text_input("Shigar da cikakken link (misali: https://example.com):", "")
    
    if st.button("Duba Tsaron Shafi"):
        if url_input:
            if not url_input.startswith(("http://", "https://")):
                url_input = "https://" + url_input
            try:
                res = requests.get(url_input, timeout=5)
                headers = res.headers
                
                security_headers = [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy"
                ]
                
                st.subheader("Sakamakon Binciken Tsaro:")
                for header in security_headers:
                    if header in headers:
                        st.success(f"✅ **{header}**: Akwai shi (`{headers[header]}`)")
                    else:
                        st.error(f"❌ **{header}**: Babu shi (Yana iya zama barazanar tsaro)")
                        
                with st.expander("Duba dukkan Headers din shafin"):
                    st.json(dict(headers))
            except Exception as e:
                st.error(f"Ba a iya bude shafin ba: {e}")
        else:
            st.warning("Da fatan za a shigar da URL.")
import streamlit as st
import requests
import socket

# Saitin shafin farko (Page Configuration)
st.set_page_config(
    page_title="H-TECH INTELLIGENCE | OSINT & Cyber Tool",
    page_icon="🛡️",
    layout="wide"
)

# Taken shafi (Header)
st.title("🛡️ H-TECH INTELLIGENCE")
st.subheader("Cybersecurity & OSINT Reconnaissance Dashboard")
st.markdown("---")

# Zabin bincike a gefe (Sidebar)
st.sidebar.header("🔍 Zabi Nau'in Bincike")
tool_choice = st.sidebar.radio(
    "Abin da kake son bincikawa:",
    ("Domain & IP Lookup", "IP Geolocation", "Website Security Headers")
)

st.sidebar.markdown("---")
st.sidebar.info("⚠️ **Gargadi:** An yi wannan manhaja ne don ilimi da binciken tsaro na halal kadai.")

# 1. DOMAIN & IP LOOKUP
if tool_choice == "Domain & IP Lookup":
    st.header("🌐 Domain to IP & DNS Recon")
    domain = st.text_input("Shigar da sunan website (misali: google.com):", "")
    
    if st.button("Fara Bincike"):
        if domain:
            try:
                # Cire http/https idan an sanya
                clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
                ip_address = socket.gethostbyname(clean_domain)
                
                st.success(f"An samu nasara! IP Address na **{clean_domain}** shine:")
                st.code(ip_address, language="text")
                
                # Neman karin bayani game da IP din
                res = requests.get(f"http://ip-api.com{ip_address}").json()
                if res.get("status") == "success":
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Kasa (Country)", res.get("country", "N/A"))
                    col2.metric("Birni (City)", res.get("city", "N/A"))
                    col3.metric("Kamfanin Hosting (ISP)", res.get("isp", "N/A"))
            except Exception as e:
                st.error(f"An samu matsala wajen binciken domain din: {e}")
        else:
            st.warning("Da fatan za a shigar da sunan website.")

# 2. IP GEOLOCATION
elif tool_choice == "IP Geolocation":
    st.header("📍 IP Address Intelligence")
    ip_input = st.text_input("Shigar da IP Address (misali: 8.8.8.8):", "")
    
    if st.button("Binciki IP"):
        if ip_input:
            try:
                response = requests.get(f"http://ip-api.com{ip_input}").json()
                if response.get("status") == "success":
                    st.json(response)
                else:
                    st.error("Wannan IP Address din bai yi daidai ba ko kuma na sirri ne (Private IP).")
            except Exception as e:
                st.error(f"Matsalar sadarwa: {e}")
        else:
            st.warning("Shigar da IP Address tukuna.")

# 3. WEBSITE SECURITY HEADERS
elif tool_choice == "Website Security Headers":
    st.header("🔒 HTTP Security Headers Analyzer")
    url_input = st.text_input("Shigar da cikakken link (misali: https://example.com):", "")
    
    if st.button("Duba Tsaron Shafi"):
        if url_input:
            if not url_input.startswith(("http://", "https://")):
                url_input = "https://" + url_input
            try:
                res = requests.get(url_input, timeout=5)
                headers = res.headers
                
                security_headers = [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy"
                ]
                
                st.subheader("Sakamakon Binciken Tsaro:")
                for header in security_headers:
                    if header in headers:
                        st.success(f"✅ **{header}**: Akwai shi (`{headers[header]}`)")
                    else:
                        st.error(f"❌ **{header}**: Babu shi (Yana iya zama barazanar tsaro)")
                        
                with st.expander("Duba dukkan Headers din shafin"):
                    st.json(dict(headers))
            except Exception as e:
                st.error(f"Ba a iya bude shafin ba: {e}")
        else:
            st.warning("Da fatan za a shigar da URL.")
import streamlit as st
import requests
import socket

# Saitin shafin farko (Page Configuration)
st.set_page_config(
    page_title="H-TECH INTELLIGENCE | OSINT & Cyber Tool",
    page_icon="🛡️",
    layout="wide"
)

# Taken shafi (Header)
st.title("🛡️ H-TECH INTELLIGENCE")
st.subheader("Cybersecurity & OSINT Reconnaissance Dashboard")
st.markdown("---")

# Zabin bincike a gefe (Sidebar)
st.sidebar.header("🔍 Zabi Nau'in Bincike")
tool_choice = st.sidebar.radio(
    "Abin da kake son bincikawa:",
    ("Domain & IP Lookup", "IP Geolocation", "Website Security Headers")
)

st.sidebar.markdown("---")
st.sidebar.info("⚠️ **Gargadi:** An yi wannan manhaja ne don ilimi da binciken tsaro na halal kadai.")

# 1. DOMAIN & IP LOOKUP
if tool_choice == "Domain & IP Lookup":
    st.header("🌐 Domain to IP & DNS Recon")
    domain = st.text_input("Shigar da sunan website (misali: google.com):", "")
    
    if st.button("Fara Bincike"):
        if domain:
            try:
                # Cire http/https idan an sanya
                clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
                ip_address = socket.gethostbyname(clean_domain)
                
                st.success(f"An samu nasara! IP Address na **{clean_domain}** shine:")
                st.code(ip_address, language="text")
                
                # Neman karin bayani game da IP din
                res = requests.get(f"http://ip-api.com{ip_address}").json()
                if res.get("status") == "success":
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Kasa (Country)", res.get("country", "N/A"))
                    col2.metric("Birni (City)", res.get("city", "N/A"))
                    col3.metric("Kamfanin Hosting (ISP)", res.get("isp", "N/A"))
            except Exception as e:
                st.error(f"An samu matsala wajen binciken domain din: {e}")
        else:
            st.warning("Da fatan za a shigar da sunan website.")

# 2. IP GEOLOCATION
elif tool_choice == "IP Geolocation":
    st.header("📍 IP Address Intelligence")
    ip_input = st.text_input("Shigar da IP Address (misali: 8.8.8.8):", "")
    
    if st.button("Binciki IP"):
        if ip_input:
            try:
                response = requests.get(f"http://ip-api.com{ip_input}").json()
                if response.get("status") == "success":
                    st.json(response)
                else:
                    st.error("Wannan IP Address din bai yi daidai ba ko kuma na sirri ne (Private IP).")
            except Exception as e:
                st.error(f"Matsalar sadarwa: {e}")
        else:
            st.warning("Shigar da IP Address tukuna.")

# 3. WEBSITE SECURITY HEADERS
elif tool_choice == "Website Security Headers":
    st.header("🔒 HTTP Security Headers Analyzer")
    url_input = st.text_input("Shigar da cikakken link (misali: https://example.com):", "")
    
    if st.button("Duba Tsaron Shafi"):
        if url_input:
            if not url_input.startswith(("http://", "https://")):
                url_input = "https://" + url_input
            try:
                res = requests.get(url_input, timeout=5)
                headers = res.headers
                
                security_headers = [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy"
                ]
                
                st.subheader("Sakamakon Binciken Tsaro:")
                for header in security_headers:
                    if header in headers:
                        st.success(f"✅ **{header}**: Akwai shi (`{headers[header]}`)")
                    else:
                        st.error(f"❌ **{header}**: Babu shi (Yana iya zama barazanar tsaro)")
                        
                with st.expander("Duba dukkan Headers din shafin"):
                    st.json(dict(headers))
            except Exception as e:
                st.error(f"Ba a iya bude shafin ba: {e}")
        else:
            st.warning("Da fatan za a shigar da URL.")
import streamlit as st
import requests
import socket

# Saitin shafin farko (Page Configuration)
st.set_page_config(
    page_title="H-TECH INTELLIGENCE | OSINT & Cyber Tool",
    page_icon="🛡️",
    layout="wide"
)

# Taken shafi (Header)
st.title("🛡️ H-TECH INTELLIGENCE")
st.subheader("Cybersecurity & OSINT Reconnaissance Dashboard")
st.markdown("---")

# Zabin bincike a gefe (Sidebar)
st.sidebar.header("🔍 Zabi Nau'in Bincike")
tool_choice = st.sidebar.radio(
    "Abin da kake son bincikawa:",
    ("Domain & IP Lookup", "IP Geolocation", "Website Security Headers")
)

st.sidebar.markdown("---")
st.sidebar.info("⚠️ **Gargadi:** An yi wannan manhaja ne don ilimi da binciken tsaro na halal kadai.")

# 1. DOMAIN & IP LOOKUP
if tool_choice == "Domain & IP Lookup":
    st.header("🌐 Domain to IP & DNS Recon")
    domain = st.text_input("Shigar da sunan website (misali: google.com):", "")
    
    if st.button("Fara Bincike"):
        if domain:
            try:
                # Cire http/https idan an sanya
                clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
                ip_address = socket.gethostbyname(clean_domain)
                
                st.success(f"An samu nasara! IP Address na **{clean_domain}** shine:")
                st.code(ip_address, language="text")
                
                # Neman karin bayani game da IP din
                res = requests.get(f"http://ip-api.com{ip_address}").json()
                if res.get("status") == "success":
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Kasa (Country)", res.get("country", "N/A"))
                    col2.metric("Birni (City)", res.get("city", "N/A"))
                    col3.metric("Kamfanin Hosting (ISP)", res.get("isp", "N/A"))
            except Exception as e:
                st.error(f"An samu matsala wajen binciken domain din: {e}")
        else:
            st.warning("Da fatan za a shigar da sunan website.")

# 2. IP GEOLOCATION
elif tool_choice == "IP Geolocation":
    st.header("📍 IP Address Intelligence")
    ip_input = st.text_input("Shigar da IP Address (misali: 8.8.8.8):", "")
    
    if st.button("Binciki IP"):
        if ip_input:
            try:
                response = requests.get(f"http://ip-api.com{ip_input}").json()
                if response.get("status") == "success":
                    st.json(response)
                else:
                    st.error("Wannan IP Address din bai yi daidai ba ko kuma na sirri ne (Private IP).")
            except Exception as e:
                st.error(f"Matsalar sadarwa: {e}")
        else:
            st.warning("Shigar da IP Address tukuna.")

# 3. WEBSITE SECURITY HEADERS
elif tool_choice == "Website Security Headers":
    st.header("🔒 HTTP Security Headers Analyzer")
    url_input = st.text_input("Shigar da cikakken link (misali: https://example.com):", "")
    
    if st.button("Duba Tsaron Shafi"):
        if url_input:
            if not url_input.startswith(("http://", "https://")):
                url_input = "https://" + url_input
            try:
                res = requests.get(url_input, timeout=5)
                headers = res.headers
                
                security_headers = [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy"
                ]
                
                st.subheader("Sakamakon Binciken Tsaro:")
                for header in security_headers:
                    if header in headers:
                        st.success(f"✅ **{header}**: Akwai shi (`{headers[header]}`)")
                    else:
                        st.error(f"❌ **{header}**: Babu shi (Yana iya zama barazanar tsaro)")
                        
                with st.expander("Duba dukkan Headers din shafin"):
                    st.json(dict(headers))
            except Exception as e:
                st.error(f"Ba a iya bude shafin ba: {e}")
        else:
            st.warning("Da fatan za a shigar da URL.")
import streamlit as st
import requests
import socket

# Saitin shafin farko (Page Configuration)
st.set_page_config(
    page_title="H-TECH INTELLIGENCE | OSINT & Cyber Tool",
    page_icon="🛡️",
    layout="wide"
)

# Taken shafi (Header)
st.title("🛡️ H-TECH INTELLIGENCE")
st.subheader("Cybersecurity & OSINT Reconnaissance Dashboard")
st.markdown("---")

# Zabin bincike a gefe (Sidebar)
st.sidebar.header("🔍 Zabi Nau'in Bincike")
tool_choice = st.sidebar.radio(
    "Abin da kake son bincikawa:",
    ("Domain & IP Lookup", "IP Geolocation", "Website Security Headers")
)

st.sidebar.markdown("---")
st.sidebar.info("⚠️ **Gargadi:** An yi wannan manhaja ne don ilimi da binciken tsaro na halal kadai.")

# 1. DOMAIN & IP LOOKUP
if tool_choice == "Domain & IP Lookup":
    st.header("🌐 Domain to IP & DNS Recon")
    domain = st.text_input("Shigar da sunan website (misali: google.com):", "")
    
    if st.button("Fara Bincike"):
        if domain:
            try:
                # Cire http/https idan an sanya
                clean_domain = domain.replace("https://", "").replace("http://", "").split("/")[0]
                ip_address = socket.gethostbyname(clean_domain)
                
                st.success(f"An samu nasara! IP Address na **{clean_domain}** shine:")
                st.code(ip_address, language="text")
                
                # Neman karin bayani game da IP din
                res = requests.get(f"http://ip-api.com{ip_address}").json()
                if res.get("status") == "success":
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Kasa (Country)", res.get("country", "N/A"))
                    col2.metric("Birni (City)", res.get("city", "N/A"))
                    col3.metric("Kamfanin Hosting (ISP)", res.get("isp", "N/A"))
            except Exception as e:
                st.error(f"An samu matsala wajen binciken domain din: {e}")
        else:
            st.warning("Da fatan za a shigar da sunan website.")

# 2. IP GEOLOCATION
elif tool_choice == "IP Geolocation":
    st.header("📍 IP Address Intelligence")
    ip_input = st.text_input("Shigar da IP Address (misali: 8.8.8.8):", "")
    
    if st.button("Binciki IP"):
        if ip_input:
            try:
                response = requests.get(f"http://ip-api.com{ip_input}").json()
                if response.get("status") == "success":
                    st.json(response)
                else:
                    st.error("Wannan IP Address din bai yi daidai ba ko kuma na sirri ne (Private IP).")
            except Exception as e:
                st.error(f"Matsalar sadarwa: {e}")
        else:
            st.warning("Shigar da IP Address tukuna.")

# 3. WEBSITE SECURITY HEADERS
elif tool_choice == "Website Security Headers":
    st.header("🔒 HTTP Security Headers Analyzer")
    url_input = st.text_input("Shigar da cikakken link (misali: https://example.com):", "")
    
    if st.button("Duba Tsaron Shafi"):
        if url_input:
            if not url_input.startswith(("http://", "https://")):
                url_input = "https://" + url_input
            try:
                res = requests.get(url_input, timeout=5)
                headers = res.headers
                
                security_headers = [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy"
                ]
                
                st.subheader("Sakamakon Binciken Tsaro:")
                for header in security_headers:
                    if header in headers:
                        st.success(f"✅ **{header}**: Akwai shi (`{headers[header]}`)")
                    else:
                        st.error(f"❌ **{header}**: Babu shi (Yana iya zama barazanar tsaro)")
                        
                with st.expander("Duba dukkan Headers din shafin"):
                    st.json(dict(headers))
            except Exception as e:
                st.error(f"Ba a iya bude shafin ba: {e}")
        else:
            st.warning("Da fatan za a shigar da URL.")
