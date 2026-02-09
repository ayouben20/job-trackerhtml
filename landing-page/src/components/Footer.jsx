import React from 'react';
import { RocketLaunch } from "../icons";

const Footer = () => {
    return (
        <footer className="footer-section">
            <div className="container">
                <div className="footer-content">
                    <div className="footer-brand">
                        <div className="logo">
                            <RocketLaunch weight="fill" />
                            <span>JobTrack Pro</span>
                        </div>
                        <p>The Career Operating System.</p>
                    </div>
                    <div className="footer-links">
                        <a href="#">Documentation</a>
                        <a href="#trust">Privacy</a>
                        <a href="#">GitHub</a>
                    </div>
                </div>
                <div className="footer-bottom">
                    &copy; 2024 JobTrack Pro Ultimate. Built for the ambitious.
                </div>
            </div>
        </footer>
    );
};

export default Footer;
