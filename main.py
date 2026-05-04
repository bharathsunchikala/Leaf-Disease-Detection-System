import os
import re

import requests
import streamlit as st


st.set_page_config(
    page_title="Leaf Disease Detection",
    layout="wide",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Manrope:wght@400;500;600;700;800&display=swap');

    .stAppDeployButton,
    [data-testid="stHeaderActionElements"],
    [data-testid="stToolbar"] {
        display: none;
    }

    .stApp {
        background:
            radial-gradient(circle at top left, rgba(245, 176, 65, 0.22), transparent 25%),
            radial-gradient(circle at top right, rgba(56, 142, 60, 0.18), transparent 28%),
            linear-gradient(180deg, #eef7f1 0%, #f7f3e8 45%, #edf4e3 100%);
        color: #1f3525;
        font-family: 'Manrope', sans-serif;
    }

    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 4rem;
        max-width: 1220px;
    }

    h1, h2, h3 {
        font-family: 'DM Serif Display', serif !important;
        letter-spacing: 0.02em;
    }

    .hero-shell {
        position: relative;
        overflow: hidden;
        border-radius: 32px;
        padding: 2.2rem 2.2rem 1.8rem 2.2rem;
        margin-bottom: 1.5rem;
        background:
            linear-gradient(135deg, rgba(19, 74, 46, 0.96) 0%, rgba(50, 104, 49, 0.93) 48%, rgba(203, 154, 71, 0.92) 100%);
        box-shadow: 0 30px 70px rgba(32, 62, 38, 0.18);
        color: #f9f7ef;
    }

    .hero-shell::before {
        content: "";
        position: absolute;
        inset: 0;
        background:
            radial-gradient(circle at 10% 15%, rgba(255,255,255,0.16), transparent 20%),
            radial-gradient(circle at 82% 18%, rgba(255,255,255,0.12), transparent 16%),
            linear-gradient(180deg, transparent 0%, rgba(9, 31, 15, 0.28) 100%);
        pointer-events: none;
    }

    .hero-grid {
        position: relative;
        z-index: 1;
        display: grid;
        grid-template-columns: 1.15fr 0.85fr;
        gap: 1.6rem;
        align-items: center;
    }

    .eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.45rem 0.9rem;
        border-radius: 999px;
        background: rgba(255, 247, 224, 0.14);
        border: 1px solid rgba(255, 255, 255, 0.14);
        font-size: 0.88rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    .creator-signature {
        display: inline-flex;
        align-items: center;
        gap: 0.9rem;
        margin: 1rem 0 0.2rem 0;
        padding: 0.8rem 1rem;
        border-radius: 18px;
        background: rgba(255, 247, 235, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.16);
        box-shadow: 0 18px 32px rgba(14, 33, 18, 0.12);
        backdrop-filter: blur(5px);
    }

    .creator-signature .mark {
        width: 44px;
        height: 44px;
        border-radius: 14px;
        display: grid;
        place-items: center;
        background: linear-gradient(135deg, #f4c14d 0%, #ef9b2d 100%);
        color: #2f2912;
        font-weight: 900;
        font-size: 1rem;
        letter-spacing: 0.08em;
    }

    .creator-signature .meta {
        display: flex;
        flex-direction: column;
        gap: 0.15rem;
    }

    .creator-signature .label {
        font-size: 0.74rem;
        font-weight: 800;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: rgba(255, 248, 236, 0.72);
    }

    .creator-signature .name {
        font-size: 1.08rem;
        font-weight: 800;
        color: #fff8ec;
        line-height: 1.25;
    }

    .hero-title {
        margin: 1.1rem 0 0.8rem 0;
        font-size: clamp(2.8rem, 4vw, 4.8rem);
        line-height: 0.96;
        color: #fff7eb;
    }

    .hero-copy {
        max-width: 46rem;
        font-size: 1.05rem;
        line-height: 1.75;
        color: rgba(255, 247, 235, 0.88);
        margin-bottom: 1.25rem;
    }

    .hero-chip-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.7rem;
        margin-bottom: 1.35rem;
    }

    .hero-chip {
        padding: 0.7rem 0.95rem;
        border-radius: 16px;
        background: rgba(255, 247, 235, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.14);
        font-size: 0.94rem;
        color: #fffaf1;
        backdrop-filter: blur(4px);
    }

    .hero-cta-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.85rem;
        margin-bottom: 1.3rem;
    }

    .hero-cta {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 0.9rem 1.25rem;
        border-radius: 14px;
        text-decoration: none;
        font-weight: 800;
        transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
    }

    .hero-cta.primary {
        background: linear-gradient(135deg, #f4c14d 0%, #ef9b2d 100%);
        color: #2f2912;
        box-shadow: 0 18px 30px rgba(245, 177, 77, 0.28);
    }

    .hero-cta.secondary {
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.14);
        color: #fff8ef;
    }

    .hero-cta:hover {
        transform: translateY(-3px);
    }

    .hero-stats {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.85rem;
        margin-top: 1rem;
    }

    .hero-stat {
        padding: 1rem;
        border-radius: 18px;
        background: rgba(13, 36, 18, 0.22);
        border: 1px solid rgba(255,255,255,0.12);
    }

    .hero-stat strong {
        display: block;
        font-size: 1.5rem;
        color: #fff4de;
    }

    .hero-stat span {
        color: rgba(255, 249, 238, 0.74);
        font-size: 0.92rem;
    }

    .scene-card {
        position: relative;
        min-height: 470px;
        border-radius: 28px;
        overflow: hidden;
        background:
            radial-gradient(circle at 18% 15%, rgba(255, 216, 111, 0.95), rgba(255, 216, 111, 0.25) 18%, transparent 20%),
            linear-gradient(180deg, #8fd8f7 0%, #c6f1ff 42%, #f3d483 42%, #bf8a36 43%, #7eb05f 44%, #477635 100%);
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.35);
    }

    .scene-card::before,
    .scene-card::after {
        content: "";
        position: absolute;
        width: 180px;
        height: 55px;
        background: rgba(255,255,255,0.72);
        border-radius: 999px;
        filter: blur(1px);
        animation: drift 15s linear infinite;
    }

    .scene-card::before {
        top: 56px;
        left: -30px;
    }

    .scene-card::after {
        top: 120px;
        right: -18px;
        width: 120px;
        animation-duration: 19s;
    }

    .hill-back,
    .hill-front {
        position: absolute;
        inset-inline: -8%;
        border-radius: 50%;
    }

    .hill-back {
        height: 42%;
        bottom: 18%;
        background: linear-gradient(180deg, #6ba455 0%, #4f873e 100%);
    }

    .hill-front {
        height: 37%;
        bottom: -6%;
        background: linear-gradient(180deg, #5b8c3e 0%, #2c5b2f 100%);
    }

    .field-stripe {
        position: absolute;
        height: 12px;
        left: -10%;
        right: -10%;
        border-radius: 999px;
        background: rgba(239, 213, 109, 0.3);
        transform: rotate(-6deg);
    }

    .field-1 { bottom: 105px; }
    .field-2 { bottom: 74px; }
    .field-3 { bottom: 43px; }

    .plant {
        position: absolute;
        bottom: 62px;
        width: 16px;
        height: 92px;
        background: linear-gradient(180deg, #3c7c34 0%, #1b4f25 100%);
        border-radius: 999px;
        transform-origin: bottom center;
        animation: sway 4s ease-in-out infinite;
    }

    .plant::before,
    .plant::after {
        content: "";
        position: absolute;
        width: 38px;
        height: 20px;
        background: linear-gradient(135deg, #8fd264 0%, #2b7d35 100%);
        border-radius: 100% 0 100% 0;
    }

    .plant::before {
        top: 18px;
        left: -28px;
        transform: rotate(-18deg);
    }

    .plant::after {
        top: 36px;
        right: -28px;
        transform: scaleX(-1) rotate(-18deg);
    }

    .plant.one { left: 15%; animation-delay: 0.3s; }
    .plant.two { left: 28%; height: 110px; animation-delay: 1.1s; }
    .plant.three { left: 62%; height: 116px; animation-delay: 0.7s; }
    .plant.four { left: 75%; height: 98px; animation-delay: 1.7s; }

    .farmer {
        position: absolute;
        right: 16%;
        bottom: 88px;
        width: 138px;
        height: 220px;
        animation: bob 3.8s ease-in-out infinite;
    }

    .farmer-head {
        position: absolute;
        top: 26px;
        left: 54px;
        width: 42px;
        height: 42px;
        border-radius: 50%;
        background: #f2c19c;
        z-index: 2;
    }

    .farmer-hat {
        position: absolute;
        top: 10px;
        left: 41px;
        width: 70px;
        height: 22px;
        border-radius: 999px;
        background: #d79534;
        z-index: 3;
    }

    .farmer-hat::before {
        content: "";
        position: absolute;
        left: 13px;
        bottom: 12px;
        width: 44px;
        height: 24px;
        border-radius: 16px 16px 8px 8px;
        background: #b56a1e;
    }

    .farmer-body {
        position: absolute;
        top: 66px;
        left: 43px;
        width: 56px;
        height: 78px;
        border-radius: 18px;
        background: linear-gradient(180deg, #f4b543 0%, #dc8d1f 100%);
    }

    .farmer-arm {
        position: absolute;
        top: 86px;
        width: 58px;
        height: 14px;
        border-radius: 999px;
        background: #f0be99;
        transform-origin: left center;
    }

    .farmer-arm.left {
        left: 14px;
        transform: rotate(30deg);
    }

    .farmer-arm.right {
        left: 73px;
        width: 62px;
        transform: rotate(-24deg);
    }

    .farmer-tool {
        position: absolute;
        top: 64px;
        right: 0;
        width: 12px;
        height: 112px;
        border-radius: 999px;
        background: linear-gradient(180deg, #7a5427 0%, #4f3318 100%);
        transform: rotate(8deg);
    }

    .farmer-tool::after {
        content: "";
        position: absolute;
        bottom: -4px;
        left: -18px;
        width: 46px;
        height: 16px;
        border-radius: 12px;
        background: #d0d5da;
    }

    .farmer-leg {
        position: absolute;
        top: 134px;
        width: 18px;
        height: 74px;
        border-radius: 999px;
        background: #223d55;
    }

    .farmer-leg.left { left: 53px; transform: rotate(7deg); }
    .farmer-leg.right { left: 77px; transform: rotate(-7deg); }

    .floating-badge {
        position: absolute;
        padding: 0.7rem 0.85rem;
        border-radius: 18px;
        background: rgba(255,255,255,0.88);
        color: #20432d;
        box-shadow: 0 16px 35px rgba(22, 53, 29, 0.14);
        font-size: 0.84rem;
        font-weight: 800;
        animation: floaty 5.5s ease-in-out infinite;
    }

    .floating-badge.top { top: 34px; right: 24px; }
    .floating-badge.bottom { bottom: 168px; left: 20px; animation-delay: 1.2s; }

    .section-heading {
        margin: 0 0 0.4rem 0;
        font-size: 2.2rem;
        color: #1b3d26;
    }

    .section-copy {
        color: #4e6654;
        line-height: 1.7;
        margin-bottom: 1.15rem;
    }

    .story-shell {
        position: relative;
        overflow: hidden;
        border-radius: 28px;
        padding: 1.4rem;
        margin: 0.9rem 0 1.4rem 0;
        background: linear-gradient(180deg, rgba(255,255,255,0.82) 0%, rgba(248, 243, 231, 0.94) 100%);
        border: 1px solid rgba(53, 92, 48, 0.1);
        box-shadow: 0 26px 50px rgba(51, 76, 47, 0.08);
    }

    .slider-controls {
        display: flex;
        gap: 0.75rem;
        margin-bottom: 1rem;
        flex-wrap: wrap;
    }

    .slider-controls label {
        cursor: pointer;
        padding: 0.72rem 1rem;
        border-radius: 999px;
        background: #e9f0df;
        color: #31523b;
        border: 1px solid rgba(49, 82, 59, 0.08);
        font-size: 0.92rem;
        font-weight: 800;
        transition: all 0.25s ease;
    }

    .slider-shell input {
        display: none;
    }

    .slides-window {
        overflow: hidden;
        border-radius: 24px;
    }

    .slides-track {
        display: flex;
        width: 400%;
        transition: transform 0.7s cubic-bezier(0.77, 0, 0.18, 1);
    }

    .slide {
        width: 25%;
        padding: 1.45rem;
        min-height: 290px;
        box-sizing: border-box;
    }

    .slide-grid {
        display: grid;
        grid-template-columns: 1fr 0.92fr;
        gap: 1rem;
        align-items: stretch;
    }

    .slide-card {
        border-radius: 24px;
        padding: 1.4rem;
        background: linear-gradient(180deg, rgba(255,255,255,0.95) 0%, rgba(243, 247, 235, 0.92) 100%);
        border: 1px solid rgba(49, 82, 59, 0.08);
        box-shadow: 0 12px 28px rgba(60, 88, 50, 0.08);
    }

    .slide-card h3 {
        margin: 0 0 0.6rem 0;
        font-size: 2rem;
        color: #1d4027;
    }

    .slide-card p {
        margin: 0;
        color: #54695a;
        line-height: 1.75;
    }

    .mini-grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 0.8rem;
        margin-top: 1rem;
    }

    .mini-pill {
        padding: 0.8rem 0.9rem;
        border-radius: 18px;
        background: #edf5e5;
        color: #2f4b34;
        font-weight: 700;
        font-size: 0.92rem;
    }

    .visual-card {
        position: relative;
        overflow: hidden;
        border-radius: 26px;
        min-height: 250px;
        background: linear-gradient(160deg, #173c2b 0%, #265f37 58%, #f0b242 100%);
        color: #fff9ee;
    }

    .visual-card.soft {
        background: linear-gradient(160deg, #f4f0df 0%, #d4e7c0 58%, #7ba55e 100%);
        color: #1d3e27;
    }

    .visual-card.sunrise {
        background: linear-gradient(160deg, #1b3554 0%, #49704b 44%, #f0b35b 100%);
    }

    .visual-card .inner {
        position: absolute;
        inset: 0;
        padding: 1.35rem;
    }

    .ring {
        position: absolute;
        border: 1px solid rgba(255,255,255,0.24);
        border-radius: 50%;
        animation: pulse 4s ease-in-out infinite;
    }

    .ring.one { width: 130px; height: 130px; right: 24px; top: 18px; }
    .ring.two { width: 220px; height: 220px; right: -34px; top: -24px; animation-delay: 1.2s; }

    .project-ribbon {
        display: inline-block;
        padding: 0.5rem 0.75rem;
        border-radius: 999px;
        background: rgba(255,255,255,0.16);
        border: 1px solid rgba(255,255,255,0.14);
        font-size: 0.8rem;
        font-weight: 800;
        letter-spacing: 0.06em;
        text-transform: uppercase;
    }

    .scan-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.7rem;
        margin-top: 1.1rem;
    }

    .scan-cell {
        border-radius: 16px;
        min-height: 74px;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.12);
        animation: blink 3s ease-in-out infinite;
    }

    .scan-cell:nth-child(2) { animation-delay: 0.8s; }
    .scan-cell:nth-child(3) { animation-delay: 1.6s; }

    .timeline {
        display: grid;
        gap: 0.85rem;
        margin-top: 1rem;
    }

    .timeline-item {
        padding: 0.9rem 1rem;
        border-left: 4px solid #efb142;
        border-radius: 12px;
        background: rgba(255,255,255,0.74);
        color: #26452f;
        font-weight: 700;
    }

    #story-1:checked ~ .slides-window .slides-track { transform: translateX(0%); }
    #story-2:checked ~ .slides-window .slides-track { transform: translateX(-25%); }
    #story-3:checked ~ .slides-window .slides-track { transform: translateX(-50%); }
    #story-4:checked ~ .slides-window .slides-track { transform: translateX(-75%); }

    #story-1:checked ~ .slider-controls label[for="story-1"],
    #story-2:checked ~ .slider-controls label[for="story-2"],
    #story-3:checked ~ .slider-controls label[for="story-3"],
    #story-4:checked ~ .slider-controls label[for="story-4"] {
        background: #1f4b2f;
        color: #fff7ec;
        box-shadow: 0 12px 24px rgba(31, 75, 47, 0.18);
        transform: translateY(-2px);
    }

    .feature-strip {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 1rem;
        margin: 1.1rem 0 1.4rem 0;
    }

    .feature-card {
        padding: 1.15rem;
        border-radius: 22px;
        background: rgba(255,255,255,0.78);
        border: 1px solid rgba(37, 73, 41, 0.08);
        box-shadow: 0 16px 32px rgba(44, 72, 40, 0.07);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }

    .feature-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 24px 36px rgba(44, 72, 40, 0.1);
    }

    .feature-card strong {
        display: block;
        font-size: 1.05rem;
        color: #23432b;
        margin-bottom: 0.35rem;
    }

    .feature-card span {
        color: #5c705e;
        line-height: 1.65;
        font-size: 0.92rem;
    }

    .upload-shell {
        padding: 1.5rem;
        border-radius: 28px;
        background: linear-gradient(180deg, rgba(255,255,255,0.9) 0%, rgba(244, 239, 227, 0.95) 100%);
        border: 1px solid rgba(42, 72, 44, 0.08);
        box-shadow: 0 26px 50px rgba(48, 76, 44, 0.08);
        margin-bottom: 1rem;
    }

    .panel-title {
        margin: 0 0 0.35rem 0;
        font-size: 2rem;
        color: #1b3c25;
    }

    .panel-copy {
        color: #617665;
        line-height: 1.7;
        margin-bottom: 1rem;
    }

    .preview-shell {
        padding: 1rem;
        border-radius: 24px;
        background: linear-gradient(180deg, #f5f9ee 0%, #ffffff 100%);
        border: 1px dashed rgba(51, 95, 58, 0.22);
        min-height: 420px;
    }

    .preview-empty {
        display: grid;
        place-items: center;
        min-height: 360px;
        border-radius: 22px;
        background: linear-gradient(180deg, rgba(214, 235, 200, 0.42) 0%, rgba(255, 246, 227, 0.58) 100%);
        color: #5c715d;
        text-align: center;
        padding: 1.5rem;
    }

    .preview-empty strong {
        display: block;
        color: #23452c;
        margin-bottom: 0.4rem;
        font-size: 1.05rem;
    }

    .result-card {
        background: rgba(255,255,255,0.95);
        border-radius: 26px;
        box-shadow: 0 24px 40px rgba(44,62,80,0.09);
        padding: 1.8rem;
        margin-top: 1rem;
        border: 1px solid rgba(42, 79, 47, 0.08);
    }

    .disease-title {
        color: #1b5e20;
        font-size: 2.3rem;
        font-weight: 700;
        margin-bottom: 0.8rem;
        letter-spacing: 0.02em;
    }

    .section-title {
        color: #244f2d;
        font-size: 1.12rem;
        margin-top: 1.15rem;
        margin-bottom: 0.45rem;
        font-weight: 800;
    }

    .timestamp {
        color: #6c7d6f;
        font-size: 0.92rem;
        margin-top: 1.15rem;
        text-align: right;
    }

    .info-badge {
        display: inline-block;
        background: #edf5e6;
        color: #244e2c;
        border-radius: 999px;
        padding: 0.5rem 0.82rem;
        font-size: 0.95rem;
        margin-right: 0.45rem;
        margin-bottom: 0.45rem;
        font-weight: 700;
    }

    .symptom-list, .cause-list, .treatment-list {
        margin-left: 0.8rem;
        margin-bottom: 0.45rem;
        color: #516553;
        line-height: 1.7;
    }

    @keyframes drift {
        0% { transform: translateX(0); }
        50% { transform: translateX(22px); }
        100% { transform: translateX(0); }
    }

    @keyframes sway {
        0% { transform: rotate(-3deg); }
        50% { transform: rotate(4deg); }
        100% { transform: rotate(-3deg); }
    }

    @keyframes bob {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-8px); }
        100% { transform: translateY(0px); }
    }

    @keyframes floaty {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }

    @keyframes pulse {
        0% { transform: scale(1); opacity: 0.35; }
        50% { transform: scale(1.05); opacity: 0.7; }
        100% { transform: scale(1); opacity: 0.35; }
    }

    @keyframes blink {
        0% { opacity: 0.35; transform: translateY(0); }
        50% { opacity: 1; transform: translateY(-4px); }
        100% { opacity: 0.35; transform: translateY(0); }
    }

    @media (max-width: 980px) {
        .hero-grid,
        .slide-grid,
        .feature-strip,
        .hero-stats {
            grid-template-columns: 1fr;
        }

        .scene-card {
            min-height: 380px;
        }

        .feature-strip {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }
    }

    @media (max-width: 700px) {
        .hero-shell {
            padding: 1.4rem;
            border-radius: 24px;
        }

        .feature-strip {
            grid-template-columns: 1fr;
        }

        .slide {
            min-height: 380px;
            padding: 0.75rem;
        }

        .slider-controls {
            gap: 0.55rem;
        }

        .slider-controls label {
            width: calc(50% - 0.3rem);
            text-align: center;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero-shell">
        <div class="hero-grid">
            <div>
                <div class="eyebrow">Smart Agriculture Interface</div>
                <div class="creator-signature">
                    <div class="mark">YH</div>
                    <div class="meta">
                        <span class="label">Developed By</span>
                        <span class="name">SUNCHIKALA BHARATH SIMHA RAO</span>
                    </div>
                </div>
                <h1 class="hero-title">Protect every leaf before the field loses momentum.</h1>
                <p class="hero-copy">
                    An AI-powered crop health companion built for growers, students, and agri teams.
                    Detect disease from leaf images, understand severity fast, and turn visual symptoms
                    into practical treatment guidance with a product page that tells the story clearly.
                </p>
                <div class="hero-chip-row">
                    <div class="hero-chip">Vision-based disease scanning</div>
                    <div class="hero-chip">Farmer-friendly treatment output</div>
                    <div class="hero-chip">Fast upload to diagnosis flow</div>
                </div>
                <div class="hero-cta-row">
                    <a class="hero-cta primary" href="#detector">Start Detection</a>
                    <a class="hero-cta secondary" href="#story">Explore Project Flow</a>
                </div>
                <div class="hero-stats">
                    <div class="hero-stat">
                        <strong>500+</strong>
                        <span>leaf disease patterns described by the model prompt and workflow</span>
                    </div>
                    <div class="hero-stat">
                        <strong>3 steps</strong>
                        <span>upload, analyze, act with recommendation-driven output</span>
                    </div>
                    <div class="hero-stat">
                        <strong>1 page</strong>
                        <span>storytelling, motion, and live prediction in a single experience</span>
                    </div>
                </div>
            </div>
            <div class="scene-card">
                <div class="floating-badge top">Live crop watch</div>
                <div class="floating-badge bottom">Farmer-first AI</div>
                <div class="hill-back"></div>
                <div class="field-stripe field-1"></div>
                <div class="field-stripe field-2"></div>
                <div class="field-stripe field-3"></div>
                <div class="plant one"></div>
                <div class="plant two"></div>
                <div class="plant three"></div>
                <div class="plant four"></div>
                <div class="farmer">
                    <div class="farmer-hat"></div>
                    <div class="farmer-head"></div>
                    <div class="farmer-body"></div>
                    <div class="farmer-arm left"></div>
                    <div class="farmer-arm right"></div>
                    <div class="farmer-tool"></div>
                    <div class="farmer-leg left"></div>
                    <div class="farmer-leg right"></div>
                </div>
                <div class="hill-front"></div>
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)


def render_list(section_title: str, items: list[str], css_class: str) -> None:
    if not items:
        return

    st.markdown(f"<div class='section-title'>{section_title}</div>", unsafe_allow_html=True)
    st.markdown(f"<ul class='{css_class}'>", unsafe_allow_html=True)
    for item in items:
        st.markdown(f"<li>{item}</li>", unsafe_allow_html=True)
    st.markdown("</ul>", unsafe_allow_html=True)


def build_report_text(result: dict, image_name: str) -> str:
    disease_name = result.get("disease_name") or "No disease detected"
    disease_type = result.get("disease_type", "unknown")
    severity = result.get("severity", "unknown")
    confidence = result.get("confidence", "N/A")
    timestamp = result.get("analysis_timestamp", "N/A")

    lines = [
        "LEAF DISEASE DETECTION REPORT",
        "=" * 30,
        "",
        f"Image file: {image_name}",
        f"Analysis timestamp: {timestamp}",
        f"Disease detected: {result.get('disease_detected', False)}",
        f"Disease name: {disease_name}",
        f"Disease type: {disease_type}",
        f"Severity: {severity}",
        f"Confidence: {confidence}%",
        "",
    ]

    if result.get("symptoms"):
        lines.append("Symptoms")
        lines.append("-" * 8)
        lines.extend(f"- {item}" for item in result["symptoms"])
        lines.append("")

    if result.get("possible_causes"):
        lines.append("Possible Causes")
        lines.append("-" * 15)
        lines.extend(f"- {item}" for item in result["possible_causes"])
        lines.append("")

    if result.get("treatment"):
        lines.append("Treatment Recommendations")
        lines.append("-" * 25)
        lines.extend(f"- {item}" for item in result["treatment"])
        lines.append("")

    lines.extend(
        [
            "Project Summary",
            "-" * 15,
            "This report was generated from the Leaf Disease Detection project interface.",
            "Use the result as a quick screening aid and verify important crop decisions with an agricultural expert when needed.",
        ]
    )

    return "\n".join(lines)


def build_report_filename(image_name: str) -> str:
    base_name = os.path.splitext(image_name)[0] if image_name else "leaf_analysis"
    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", base_name).strip("_")
    return f"{safe_name or 'leaf_analysis'}_report.txt"


def render_result(result: dict) -> None:
    st.markdown("<div class='result-card'>", unsafe_allow_html=True)

    if result.get("disease_type") == "invalid_image":
        st.markdown(
            "<div class='disease-title'>Invalid Image</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<div style='color: #b86424; font-size: 1.02rem; margin-bottom: 0.9rem;'>"
            "Please upload a clear image of a plant leaf for accurate disease detection."
            "</div>",
            unsafe_allow_html=True,
        )
        render_list("Issue", result.get("symptoms", []), "symptom-list")
        render_list("What to do", result.get("treatment", []), "treatment-list")
    elif result.get("disease_detected"):
        st.markdown(
            f"<div class='disease-title'>{result.get('disease_name', 'N/A')}</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<span class='info-badge'>Type: {result.get('disease_type', 'N/A')}</span>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<span class='info-badge'>Severity: {result.get('severity', 'N/A')}</span>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<span class='info-badge'>Confidence: {result.get('confidence', 'N/A')}%</span>",
            unsafe_allow_html=True,
        )
        render_list("Symptoms", result.get("symptoms", []), "symptom-list")
        render_list("Possible Causes", result.get("possible_causes", []), "cause-list")
        render_list("Treatment", result.get("treatment", []), "treatment-list")
    else:
        st.markdown(
            "<div class='disease-title'>Healthy Leaf</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<div style='color: #3e7d47; font-size: 1.02rem; margin-bottom: 0.9rem;'>"
            "No disease detected in this leaf. The plant appears healthy and stable."
            "</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<span class='info-badge'>Status: {result.get('disease_type', 'healthy')}</span>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<span class='info-badge'>Confidence: {result.get('confidence', 'N/A')}%</span>",
            unsafe_allow_html=True,
        )

    st.markdown(
        f"<div class='timestamp'>{result.get('analysis_timestamp', 'N/A')}</div>",
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)


if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "analysis_image_name" not in st.session_state:
    st.session_state.analysis_image_name = ""


local_api_url = "http://127.0.0.1:8000"
explicit_api_url = os.getenv("LEAF_API_URL")
api_url = explicit_api_url.rstrip("/") if explicit_api_url else local_api_url
backend_ready = False
backend_message = ""


def check_api(url: str, use_health: bool = False) -> tuple[bool, dict]:
    try:
        endpoint = f"{url}/health" if use_health else url
        response = requests.get(endpoint, timeout=3)
        response.raise_for_status()
        data = (
            response.json()
            if "application/json" in response.headers.get("content-type", "")
            else {}
        )
        return True, data
    except requests.RequestException:
        return False, {}


if explicit_api_url:
    ok, api_data = check_api(api_url, use_health=True)
    if ok and api_data.get("groq_api_key_configured", True):
        backend_ready = True
    elif ok:
        backend_message = (
            "The configured backend is reachable, but GROQ_API_KEY is not set there."
        )
    else:
        backend_message = f"Cannot reach the configured backend at {api_url}."
else:
    local_ok, local_data = check_api(local_api_url, use_health=True)
    if local_ok and local_data.get("groq_api_key_configured"):
        api_url = local_api_url
        backend_ready = True
    elif local_ok:
        backend_message = (
            "Local backend is running, but GROQ_API_KEY is not configured. "
            "Create a .env file and restart the backend."
        )
    else:
        backend_message = (
            "Local backend is not reachable. Start it with: "
            "python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000"
        )


st.markdown(
    """
    <section id="story">
        <h2 class="section-heading">A sliding story for the full project</h2>
        <p class="section-copy">
            Move through the project like a guided presentation: what it solves, how it works,
            why farmers care, and how the final detection experience fits together.
        </p>
        <div class="story-shell slider-shell">
            <input type="radio" id="story-1" name="story-tabs" checked>
            <input type="radio" id="story-2" name="story-tabs">
            <input type="radio" id="story-3" name="story-tabs">
            <input type="radio" id="story-4" name="story-tabs">
            <div class="slider-controls">
                <label for="story-1">Problem</label>
                <label for="story-2">Workflow</label>
                <label for="story-3">Value</label>
                <label for="story-4">Experience</label>
            </div>
            <div class="slides-window">
                <div class="slides-track">
                    <div class="slide">
                        <div class="slide-grid">
                            <div class="slide-card">
                                <h3>Field problems rarely wait.</h3>
                                <p>
                                    Farmers often notice disease after visual damage spreads. This project turns
                                    a simple leaf image into fast diagnosis support so treatment decisions can start
                                    earlier, with a cleaner digital experience that feels useful instead of technical.
                                </p>
                                <div class="mini-grid">
                                    <div class="mini-pill">Early warning from visible symptoms</div>
                                    <div class="mini-pill">Guidance built for practical action</div>
                                    <div class="mini-pill">Simple upload for non-technical users</div>
                                    <div class="mini-pill">Fast confidence and severity feedback</div>
                                </div>
                            </div>
                            <div class="visual-card">
                                <div class="inner">
                                    <div class="project-ribbon">Crop Risk Story</div>
                                    <h3 style="margin: 1rem 0 0.4rem 0; font-size: 1.85rem; color: #fff7ea;">See the stress before it spreads.</h3>
                                    <p style="color: rgba(255,248,235,0.82); line-height: 1.7;">
                                        Visual disease patterns can become the earliest signal for growers who need a fast second opinion.
                                    </p>
                                    <div class="scan-grid">
                                        <div class="scan-cell"></div>
                                        <div class="scan-cell"></div>
                                        <div class="scan-cell"></div>
                                    </div>
                                    <div class="ring one"></div>
                                    <div class="ring two"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="slide">
                        <div class="slide-grid">
                            <div class="slide-card">
                                <h3>Upload, inspect, recommend.</h3>
                                <p>
                                    The pipeline is straightforward: the user uploads an image, the model checks
                                    whether it is a real leaf, identifies disease type, estimates severity,
                                    and returns causes plus treatment recommendations in a structured result card.
                                </p>
                                <div class="timeline">
                                    <div class="timeline-item">1. Upload a leaf image from phone or desktop.</div>
                                    <div class="timeline-item">2. Analyze disease, confidence, and severity.</div>
                                    <div class="timeline-item">3. Read symptoms, causes, and treatment suggestions.</div>
                                </div>
                            </div>
                            <div class="visual-card soft">
                                <div class="inner">
                                    <div class="project-ribbon" style="background: rgba(29,62,39,0.08); border-color: rgba(29,62,39,0.08); color: #20422a;">Workflow</div>
                                    <h3 style="margin: 1rem 0 0.5rem 0; font-size: 1.8rem; color: #1d3f28;">Clean flow, low friction.</h3>
                                    <p style="color: #385742; line-height: 1.7;">
                                        The interface is designed so every screen leads naturally to the next step, without burying the useful parts.
                                    </p>
                                    <div class="mini-grid">
                                        <div class="mini-pill">Image validation</div>
                                        <div class="mini-pill">Structured AI output</div>
                                        <div class="mini-pill">Disease category</div>
                                        <div class="mini-pill">Treatment guidance</div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="slide">
                        <div class="slide-grid">
                            <div class="slide-card">
                                <h3>Built for real agricultural value.</h3>
                                <p>
                                    Beyond demo visuals, the project is useful because it combines confidence scoring,
                                    disease categories, symptom explanations, and action-oriented suggestions.
                                    That makes the result easier to trust and easier to act on.
                                </p>
                                <div class="mini-grid">
                                    <div class="mini-pill">Helpful for farmers and students</div>
                                    <div class="mini-pill">Supports education and awareness</div>
                                    <div class="mini-pill">Works as demo or portfolio project</div>
                                    <div class="mini-pill">Can grow into a full agri platform</div>
                                </div>
                            </div>
                            <div class="visual-card sunrise">
                                <div class="inner">
                                    <div class="project-ribbon">Impact</div>
                                    <h3 style="margin: 1rem 0 0.4rem 0; font-size: 1.85rem; color: #fff8eb;">Technology that feels close to the field.</h3>
                                    <p style="color: rgba(255,248,235,0.82); line-height: 1.7;">
                                        The strongest part of the project is turning AI output into information a grower can use quickly.
                                    </p>
                                    <div class="timeline">
                                        <div class="timeline-item" style="background: rgba(255,255,255,0.12); color: #fff8ec;">Confidence-based diagnosis</div>
                                        <div class="timeline-item" style="background: rgba(255,255,255,0.12); color: #fff8ec;">Symptom-to-treatment reasoning</div>
                                        <div class="timeline-item" style="background: rgba(255,255,255,0.12); color: #fff8ec;">Portfolio-ready product presentation</div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="slide">
                        <div class="slide-grid">
                            <div class="slide-card">
                                <h3>Now the interface tells the same story.</h3>
                                <p>
                                    The front page is no longer a plain upload form. It now acts like a landing page,
                                    presentation deck, and working detector at once: animation in the hero, a sliding
                                    project story, and the live analysis area below.
                                </p>
                                <div class="mini-grid">
                                    <div class="mini-pill">Animated plants and farmer scene</div>
                                    <div class="mini-pill">Slide-based information layout</div>
                                    <div class="mini-pill">Modern visual hierarchy</div>
                                    <div class="mini-pill">Integrated live detector section</div>
                                </div>
                            </div>
                            <div class="visual-card">
                                <div class="inner">
                                    <div class="project-ribbon">Front-End Upgrade</div>
                                    <h3 style="margin: 1rem 0 0.4rem 0; font-size: 1.9rem; color: #fff7ea;">Presentation mode meets working app.</h3>
                                    <p style="color: rgba(255,248,235,0.82); line-height: 1.7;">
                                        This lets your project feel more polished when you show it to teachers, recruiters, or teammates.
                                    </p>
                                </div>
                                <div class="ring one"></div>
                                <div class="ring two"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="feature-strip">
        <div class="feature-card">
            <strong>Disease Intelligence</strong>
            <span>Identifies disease patterns, severity, and confidence from uploaded leaf imagery.</span>
        </div>
        <div class="feature-card">
            <strong>Farmer-Friendly Output</strong>
            <span>Explains symptoms and treatment in plain language instead of raw model text.</span>
        </div>
        <div class="feature-card">
            <strong>Interactive Showcase</strong>
            <span>Combines storytelling, motion, and live analysis so the project feels complete.</span>
        </div>
        <div class="feature-card">
            <strong>Portfolio Ready</strong>
            <span>Turns a functional demo into something that looks presentable in reviews and demos.</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section id="detector" class="upload-shell">
        <h2 class="panel-title">Live Detector</h2>
        <p class="panel-copy">
            Upload a leaf image to run the disease detector. The design is richer now, but the analysis flow stays simple.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([0.95, 1.05], gap="large")

with left_col:
    st.markdown("<div class='preview-shell'>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload Leaf Image", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        st.image(uploaded_file, caption="Leaf Preview", use_container_width=True)
    else:
        st.markdown(
            """
            <div class="preview-empty">
                <div>
                    <strong>Drop a leaf image here</strong>
                    Use a clear close-up photo to get the best disease prediction and treatment guidance.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)

with right_col:
    st.markdown(
        """
        <h2 class="panel-title" style="margin-top: 0.2rem;">Project Motion Preview</h2>
        <p class="panel-copy">
            This section supports the product story while the detector stays active below.
            The page now behaves more like a modern product presentation than a plain utility page.
        </p>
        """,
        unsafe_allow_html=True,
    )
    st.image("Media/video.gif", use_container_width=True)

    if uploaded_file is not None and st.button("Analyze Leaf", use_container_width=True):
        if not backend_ready:
            st.error(backend_message or "Backend is not ready yet.")
            st.stop()

        with st.spinner("Analyzing leaf and preparing recommendations..."):
            try:
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type,
                    )
                }
                response = requests.post(
                    f"{api_url}/disease-detection-file",
                    files=files,
                    timeout=60,
                )

                if response.status_code != 200:
                    try:
                        error_detail = response.json().get("detail", response.text)
                    except ValueError:
                        error_detail = response.text
                    st.error(f"API Error {response.status_code}: {error_detail}")
                    st.stop()

                st.session_state.analysis_result = response.json()
                st.session_state.analysis_image_name = uploaded_file.name
            except Exception as exc:
                st.error(f"Error: {exc}")

    if st.session_state.analysis_result is not None:
        render_result(st.session_state.analysis_result)

        report_text = build_report_text(
            st.session_state.analysis_result,
            st.session_state.analysis_image_name or "leaf_image",
        )
        st.download_button(
            "Download Report",
            data=report_text,
            file_name=build_report_filename(st.session_state.analysis_image_name),
            mime="text/plain",
            use_container_width=True,
        )
