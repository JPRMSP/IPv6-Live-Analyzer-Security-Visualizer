import streamlit as st
import ipaddress
import random
import hashlib
from collections import deque

st.set_page_config(page_title="IPv6 Live Analyzer & Security Visualizer", layout="wide")
st.title("🌐 IPv6 Live Analyzer & Security Visualizer")
st.caption("A real-time demo project for Next Generation IP Networks (FI1977)")

# ------------------- IPv6 ANALYZER -------------------
st.header("🧠 IPv6 Address Analyzer")
ip_input = st.text_input("Enter an IPv6 address:", "2001:0db8:85a3::8a2e:0370:7334")

if ip_input:
    try:
        ip = ipaddress.IPv6Address(ip_input)
        st.success(f"✅ Valid IPv6 Address: {ip.compressed}")
        st.write("**Address Type:**", "Multicast" if ip.is_multicast else "Unicast")
        st.write("**Global:**", ip.is_global)
        st.write("**Link-local:**", ip.is_link_local)
        st.write("**Reverse DNS:**", ip.reverse_pointer)
    except ValueError:
        st.error("❌ Invalid IPv6 Address")

# ------------------- IPv6 HEADER BUILDER -------------------
st.header("📦 IPv6 Header Builder")
src_ip = st.text_input("Source IPv6:", "2001:db8::1")
dst_ip = st.text_input("Destination IPv6:", "2001:db8::2")
payload = st.text_area("Payload Data:", "Hello, IPv6!")

if st.button("Generate IPv6 Packet"):
    try:
        ipaddress.IPv6Address(src_ip)
        ipaddress.IPv6Address(dst_ip)
        header = {
            "Version": 6,
            "Traffic Class": "00",
            "Flow Label": random.randint(0, 1048575),
            "Payload Length": len(payload),
            "Next Header": "TCP",
            "Hop Limit": 64,
            "Source Address": src_ip,
            "Destination Address": dst_ip
        }
        st.json(header)
        st.code(f"Payload: {payload}", language="plaintext")
    except ValueError:
        st.error("Invalid IPv6 Address in header fields")

# ------------------- IPSEC VISUALIZER -------------------
st.header("🔐 IPsec Security Demonstration")

key = st.text_input("Enter a secret key:", "secret123")
message = st.text_area("Message:", "IPv6 Security Example")

if st.button("Apply Authentication Header (AH)"):
    auth = hashlib.md5((message + key).encode()).hexdigest()
    st.success(f"✅ Authentication Header (MD5): {auth}")

if st.button("Apply ESP (DES-CBC Simulated)"):
    enc = "".join(chr((ord(c) + 5) % 256) for c in message)
    st.info(f"🔒 Encrypted Payload (simulated): {enc}")

# ------------------- IPv6 TUNNELING -------------------
st.header("🚇 IPv6-over-IPv4 Tunneling Demo")

ipv4_tunnel = st.text_input("IPv4 Tunnel Endpoint:", "192.0.2.1")
if st.button("Simulate Tunneling"):
    st.success(f"IPv6 packet from {src_ip} tunneled over IPv4 endpoint {ipv4_tunnel}")

# ------------------- QUEUE MANAGEMENT SIMULATOR -------------------
st.header("📶 Network Congestion Control Demo (RED)")

max_queue = st.slider("Queue Capacity", 10, 100, 50)
threshold = st.slider("RED Drop Threshold", 1, max_queue, 40)
packets = deque()

if st.button("Simulate Queue"):
    packets.clear()
    drops = 0
    for i in range(100):
        if len(packets) >= max_queue:
            drops += 1
        elif len(packets) >= threshold and random.random() < 0.3:
            drops += 1
        else:
            packets.append(f"Packet {i}")

    st.metric("Packets Dropped", drops)
    st.metric("Packets Delivered", len(packets))
    st.progress(len(packets) / 100)

st.caption("Developed for FI1977 - Next Generation IP Networks | Works on Streamlit + Colab + GitHub 🚀")
