// src/components/BaseNavbar.js
import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import NavLinks from "./NavLinks";

const BaseNavbar = () => {
    const role = localStorage.getItem("role");
    const navigate = useNavigate();
    const [sidebarOpen, setSidebarOpen] = useState(false);

    const handleLogout = () => {
        localStorage.clear(); // remove all tokens/roles
        navigate("/");
    };

    return (
        <>
            {/* Top Navbar */}
            <nav className="navbar navbar-expand-lg navbar-dark bg-dark">
                <div className="container-fluid">
                    <button
                        className="btn btn-outline-light me-2"
                        onClick={() => setSidebarOpen(!sidebarOpen)}
                    >
                        ☰
                    </button>

                    <a className="navbar-brand" href="/dashboard">
                        School SIS
                    </a>

                    <div className="collapse navbar-collapse">
                        <ul className="navbar-nav me-auto">
                            <NavLinks role={role} />
                        </ul>

                        <button
                            onClick={handleLogout}
                            className="btn btn-outline-danger"
                        >
                            Logout
                        </button>
                    </div>
                </div>
            </nav>

            {/* Sidebar */}
            <div
                className={`offcanvas offcanvas-start ${sidebarOpen ? "show" : ""}`}
                style={{ visibility: sidebarOpen ? "visible" : "hidden" }}
                tabIndex="-1"
            >
                <div className="offcanvas-header">
                    <h5 className="offcanvas-title">Menu</h5>
                    <button
                        type="button"
                        className="btn-close"
                        onClick={() => setSidebarOpen(false)}
                    ></button>
                </div>
                <div className="offcanvas-body">
                    <ul className="navbar-nav flex-column">
                        <NavLinks role={role} />
                    </ul>
                    <button
                        onClick={handleLogout}
                        className="btn btn-danger mt-3"
                    >
                        Logout
                    </button>
                </div>
            </div>
        </>
    );
};

export default BaseNavbar;
