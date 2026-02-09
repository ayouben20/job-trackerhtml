import React from 'react';
import { motion } from 'framer-motion';

const Privacy = () => {
    return (
        <section id="trust">
            <div className="container">
                <motion.div
                    className="trust-box"
                    initial={{ opacity: 0, scale: 0.95 }}
                    whileInView={{ opacity: 1, scale: 1 }}
                    viewport={{ once: true }}
                    transition={{ duration: 0.8 }}
                >
                    <h2>One lifetime purchase. Total data freedom.</h2>
                    <p>
                        Get the Ultimate Edition now for Android, Windows, and Web. Unlike other platforms, JobTrack Pro stores 100% of your data locally on your device. Zero subscriptions. Zero tracking.
                    </p>
                    <div className="trust-actions">
                        <a href="#" className="btn btn-glass">Read the Manifesto</a>
                    </div>
                </motion.div>
            </div>
        </section>
    );
};

export default Privacy;
