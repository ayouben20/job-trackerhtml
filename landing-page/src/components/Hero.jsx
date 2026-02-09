import React from 'react';
import { motion, useMotionValue, useTransform } from 'framer-motion';
import { ShieldCheck, Lightning, DeviceMobile, RocketLaunch, Plus } from "../icons";

const Hero = () => {
    const x = useMotionValue(600);
    const y = useMotionValue(300);

    const rotateX = useTransform(y, [0, 600], [10, -10]);
    const rotateY = useTransform(x, [0, 1200], [-10, 10]);

    const handleMouseMove = (e) => {
        const rect = e.currentTarget.getBoundingClientRect();
        x.set(e.clientX - rect.left);
        y.set(e.clientY - rect.top);
    };

    const handleMouseLeave = () => {
        x.set(600);
        y.set(300);
    };

    return (
        <section className="hero-section" id="hero" onMouseMove={handleMouseMove} onMouseLeave={handleMouseLeave}>
            <div className="container">
                <div className="hero-layout">
                    <motion.div
                        className="hero-content"
                        initial={{ opacity: 0, y: 30 }}
                        whileInView={{ opacity: 1, y: 0 }}
                        viewport={{ once: true }}
                        transition={{ duration: 0.8 }}
                    >
                        <div className="hero-badges">
                            <div className="badge">
                                <ShieldCheck weight="fill" color="#6366f1" size={16} /> 100% Private
                            </div>
                            <div className="badge">
                                <Lightning weight="fill" color="#f59e0b" size={16} /> Hardware Accelerated
                            </div>
                            <div className="badge">
                                <DeviceMobile weight="fill" color="#8b5cf6" size={16} /> Native Feel
                            </div>
                        </div>

                        <h1>Your Career<br /><span className="text-primary-gradient">Command Center.</span></h1>

                        <p>
                            Stop juggling spreadsheets. JobTrack Pro is the professional, privacy-first career operating system. 100% Local. Zero Tracking.
                        </p>

                        <div className="hero-actions">
                            <a href="../index.html" className="btn btn-primary">
                                Launch Application <RocketLaunch weight="bold" />
                            </a>
                            <a href="#features" className="btn btn-glass">Explore Features</a>
                        </div>
                    </motion.div>

                    <motion.div
                        className="hero-visual"
                        initial={{ opacity: 0, scale: 0.9 }}
                        whileInView={{ opacity: 1, scale: 1 }}
                        viewport={{ once: true }}
                        transition={{ duration: 1 }}
                    >
                        <motion.div
                            className="app-mockup"
                            style={{ rotateX, rotateY, perspective: 1000 }}
                        >
                            <div className="mockup-header">
                                <div className="dot red"></div>
                                <div className="dot yellow"></div>
                                <div className="dot green"></div>
                            </div>
                            <div className="mockup-body">
                                <div className="fake-sidebar">
                                    <div className="line"></div>
                                    <div className="line short"></div>
                                    <div className="line"></div>
                                    <div className="line short"></div>
                                    <div className="fake-add-btn">
                                        <Plus weight="bold" /> Add Job
                                    </div>
                                </div>
                                <div className="fake-main">
                                    <div className="fake-card card-blue"></div>
                                    <div className="fake-card card-green"></div>
                                    <div className="fake-card card-yellow"></div>
                                    <div className="fake-card card-red"></div>
                                </div>
                            </div>
                        </motion.div>
                    </motion.div>
                </div>
            </div>
        </section>
    );
};

export default Hero;
