import React from 'react';
import { motion } from 'framer-motion';
import { Desktop, ShieldCheck, Lightning, ChartLine, Check } from "../icons";

const BentoGrid = () => {
    const features = [
        {
            id: 1,
            title: "Cross-Platform Power",
            description: "Dominating your job search everywhere. Fully optimized for Android, Windows Desktop, and Web Online.",
            icon: <Desktop weight="fill" />,
            size: "large",
        },
        {
            id: 2,
            title: "Privacy First",
            description: "We don't use servers. We don't sell data. Your career history is yours.",
            icon: <ShieldCheck weight="fill" />,
            size: "tall",
            list: ["Offline Capability", "Zero Tracking Pixels", "LocalStorage Only"]
        },
        {
            id: 3,
            title: "Instant Search",
            description: "Find any job detail in milliseconds with ultra-fast local indexing.",
            icon: <Lightning weight="fill" />,
        },
        {
            id: 4,
            title: "Data Ownership",
            description: "Export completely to professional formats (Excel, PDF, JSON) instantly.",
            icon: <Check weight="bold" />,
            size: "large",
        },
        {
            id: 5,
            title: "Funnel Analytics",
            description: "Track your interview progress with powerful built-in charts.",
            icon: <ChartLine weight="fill" />,
        }
    ];

    return (
        <section id="features">
            <div className="container">
                <div className="bento-grid">
                    {features.map((feature, index) => (
                        <motion.div
                            key={feature.id}
                            className={`bento-card ${feature.size ? `bento-${feature.size}` : ''}`}
                            initial={{ opacity: 0, y: 20 }}
                            whileInView={{ opacity: 1, y: 0 }}
                            viewport={{ once: true }}
                            transition={{ delay: index * 0.1 }}
                            whileHover={{ y: -5, borderColor: 'rgba(255, 255, 255, 0.2)', backgroundColor: 'rgba(255, 255, 255, 0.03)' }}
                        >
                            <div className="bento-content">
                                <div className="bento-icon">{feature.icon}</div>
                                <h3>{feature.title}</h3>
                                <p>{feature.description}</p>
                                {feature.list && (
                                    <ul className="bento-list">
                                        {feature.list.map((item, i) => (
                                            <li key={i}>
                                                <Check weight="bold" /> {item}
                                            </li>
                                        ))}
                                    </ul>
                                )}
                            </div>
                        </motion.div>
                    ))}
                </div>
            </div>
        </section>
    );
};

export default BentoGrid;
