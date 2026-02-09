import React from 'react';
import { motion } from 'framer-motion';
import { AndroidLogo, WindowsLogo, Globe, ArrowRight } from "../icons";

const PlatformSelection = () => {
    const platforms = [
        {
            id: 'android',
            name: 'Android App',
            description: 'Get the native APK for your mobile device. Offline-first and high performance.',
            icon: <AndroidLogo weight="fill" />,
            color: '#A4C639',
            path: '../android/app/build/outputs/apk/debug/app-debug.apk',
            label: 'Download APK'
        },
        {
            id: 'desktop',
            name: 'Windows Desktop',
            description: 'The full power of JobTrack Pro on your PC. Optimized for keyboard masters.',
            icon: <WindowsLogo weight="fill" />,
            color: '#0078D7',
            path: '../electron/dist/JobTrack-Pro-Setup.exe',
            label: 'Download for Windows'
        },
        {
            id: 'web',
            name: 'Web Online',
            description: 'Access your career command center instantly from any browser, anywhere.',
            icon: <Globe weight="fill" />,
            color: '#6366f1',
            path: '../index.html',
            label: 'Open Web App'
        }
    ];

    return (
        <section className="platforms-section" id="platforms">
            <div className="container">
                <motion.div
                    className="section-header"
                    initial={{ opacity: 0, y: 20 }}
                    whileInView={{ opacity: 1, y: 0 }}
                    viewport={{ once: true }}
                >
                    <h2>Available Everywhere</h2>
                    <p>Dominate your job search across all your devices. Your data stays in sync, 100% locally.</p>
                </motion.div>

                <div className="platform-grid">
                    {platforms.map((platform, index) => (
                        <motion.a
                            key={platform.id}
                            href={platform.path}
                            className="platform-card"
                            initial={{ opacity: 0, y: 30 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: index * 0.1 }}
                            whileHover={{ y: -10, borderColor: platform.color }}
                        >
                            <div className="platform-icon" style={{ color: platform.color }}>
                                {platform.icon}
                            </div>
                            <h3>{platform.name}</h3>
                            <p>{platform.description}</p>
                            <div className="platform-action">
                                <span>{platform.label}</span>
                                <ArrowRight weight="bold" />
                            </div>
                        </motion.a>
                    ))}
                </div>
            </div>
        </section>
    );
};

export default PlatformSelection;
