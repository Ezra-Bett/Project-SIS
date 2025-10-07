// src/pages/AdminDashboardHome.js
import React, { useEffect, useState } from "react";
import axios from "axios";

const AdminDashboard = () => {
    const [stats, setStats] = useState({
        total_users: 0,
        total_teachers: 0,
        total_students: 0,
    });
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchStats = async () => {
            try {
                const token = localStorage.getItem("token");
                const response = await axios.get("http://127.0.0.1:8000/api/users/admin-stats/", {
                    headers: { Authorization: `Bearer ${token}` },
                });
                setStats(response.data);
            } catch (error) {
                console.error("Error fetching admin stats:", error);
            } finally {
                setLoading(false);
            }
        };

        fetchStats();
    }, []);

    if (loading) {
        return <p className="text-center mt-4">Loading stats...</p>;
    }

    return (
        <div className="container mt-4">
            <div className="row g-4">
                <div className="col-md-4">
                    <div className="card text-center shadow-sm border-0">
                        <div className="card-body">
                            <h5 className="card-title text-primary">Total Users</h5>
                            <p className="display-6 fw-bold">{stats.total_users}</p>
                        </div>
                    </div>
                </div>

                <div className="col-md-4">
                    <div className="card text-center shadow-sm border-0">
                        <div className="card-body">
                            <h5 className="card-title text-success">Total Teachers</h5>
                            <p className="display-6 fw-bold">{stats.total_teachers}</p>
                        </div>
                    </div>
                </div>

                <div className="col-md-4">
                    <div className="card text-center shadow-sm border-0">
                        <div className="card-body">
                            <h5 className="card-title text-info">Total Students</h5>
                            <p className="display-6 fw-bold">{stats.total_students}</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default AdminDashboard;
