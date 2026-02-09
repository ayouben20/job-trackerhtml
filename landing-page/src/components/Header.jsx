import React, { useState, useEffect } from 'react';
import { RocketLaunch } from "../icons";

const Header = () => {
    const [isScrolled, setIsScrolled] = useState(false);
    const [activeSection, setActiveSection] = useState('hero');

    useEffect(() => {
        const handleScroll = () => {
            setIsScrolled(window.scrollY > 50);

            const sections = ['hero', 'platforms', 'features', 'trust', 'shortcuts'];
            for (const section of sections.reverse()) {
                const el = document.getElementById(section);
                if (el && window.scrollY >= el.offsetTop - 200) {
                    setActiveSection(section);
                    break;
                }
            }
        };

        window.addEventListener('scroll', handleScroll);
        return () => window.removeEventListener('scroll', handleScroll);
    }, []);

    const navLinks = [
        { id: 'hero', label: 'Home' },
        { id: 'platforms', label: 'Platforms' },
        { id: 'features', label: 'Features' },
        { id: 'trust', label: 'Privacy' },
        { id: 'shortcuts', label: 'Shortcuts' },
    ];

    return (
        <header className={`navbar-header ${isScrolled ? 'scrolled' : ''}`}>
            <div className="nav-content">
                <a href="#hero" className="logo">
                    <RocketLaunch weight="fill" />
                    <span>JobTrack Pro</span>
                </a>
                <nav className="nav-links">
                    {navLinks.map((link) => (
                        <a
                            key={link.id}
                            href={`#${link.id}`}
                            className={`nav-link ${activeSection === link.id ? 'active' : ''}`}
                        >
                            {link.label}
                        </a>
                    ))}
                </nav>
                <div>
                    <a href="../index.html" className="btn btn-primary btn-nav">
                        Launch App
                    </a>
                </div>
            </div>
        </header>
    );
};

export default Header;
