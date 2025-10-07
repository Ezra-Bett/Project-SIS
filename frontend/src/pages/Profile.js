import React, { useState, useEffect } from "react";
import axios from "axios";
import BaseNavbar from "../components/BaseNavbar";


const Profile = () => {
    const [userData, setUserData] = useState(null);
    const [profileData, setProfileData] = useState({
        age: "",
        gender: "",
        dob: "",
        phone_number: "",
        parent_name: "",
        parent_phone: "",
    });
    const [loading, setLoading] = useState(true);
    const [message, setMessage] = useState(""); // text message
    const [messageType, setMessageType] = useState("info"); // 'success' | 'danger' | 'info'

    useEffect(() => {
        const token = localStorage.getItem("token");
        const headers = { Authorization: `Bearer ${token}` };

        const fetchProfile = axios.get("http://127.0.0.1:8000/api/users/profile/", { headers });
        const fetchUser = axios.get("http://127.0.0.1:8000/api/users/me/", { headers });

        Promise.all([fetchProfile, fetchUser])
            .then(([pRes, uRes]) => {
                setProfileData(pRes.data || {});
                setUserData(uRes.data || {});
                setLoading(false);
            })
            .catch((err) => {
                console.error("Error fetching profile/user:", err);
                setMessage("Failed to load profile. Check your network or auth.");
                setMessageType("danger");
                setLoading(false);
            });
    }, []);

    const handleChange = (e) => {
        const { name, value } = e.target;
        setProfileData((prev) => ({ ...prev, [name]: value }));
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        const token = localStorage.getItem("token");
        const headers = { Authorization: `Bearer ${token}` };

        // Prepare payload and remove student-only fields for non-students
        let payload = { ...profileData };
        if (userData?.role !== "student") {
            delete payload.parent_name;
            delete payload.parent_phone;
        }

        axios
            .put("http://127.0.0.1:8000/api/users/profile/", payload, { headers })
            .then((res) => {
                setProfileData(res.data || payload);
                setMessage("Profile updated successfully!");
                setMessageType("success");
                // Clear message after short delay
                setTimeout(() => setMessage(""), 4000);
            })
            .catch((err) => {
                console.error("Error updating profile:", err.response?.data || err.message);
                setMessage("Error updating profile. Check input or re-login.");
                setMessageType("danger");
            });
    };

    if (loading) {
        return (
            <div className="d-flex justify-content-center align-items-center" style={{ minHeight: 200 }}>
                <div className="spinner-border" role="status">
                    <span className="visually-hidden">Loading...</span>
                </div>
            </div>
        );
    }

    return (
        <div>

            <BaseNavbar />

            <div className="container my-4">
            <div className="card shadow-sm">
                <div className="card-body">
                    <div className="d-flex justify-content-between align-items-start mb-3">
                        <h3 className="card-title mb-0">Your Profile</h3>
                    </div>

                    {message && (
                        <div className={`alert alert-${messageType === "info" ? "info" : messageType} py-2`} role="alert">
                            {message}
                        </div>
                    )}

                    {/* Account Information */}
                    <div className="mb-4 border-bottom pb-3">
                        <h5 className="mb-3">Account Information</h5>
                        <div className="row gy-2">
                            <div className="col-md-6"><strong>First Name:</strong> {userData?.first_name || "-"}</div>
                            <div className="col-md-6"><strong>Last Name:</strong> {userData?.last_name || "-"}</div>
                            <div className="col-md-6"><strong>Email:</strong> {userData?.email || "-"}</div>
                            <div className="col-md-6"><strong>Staff/Reg No:</strong> {userData?.staff_id || userData?.registration_number || "-"}</div>
                            <div className="col-md-6"><strong>Department:</strong> {userData?.department || "-"}</div>
                            {/*<div className="col-md-6"><strong>Role:</strong> {userData?.role || "-"}</div>*/}
                        </div>
                    </div>

                    {/* Editable Profile Form */}
                    <form onSubmit={handleSubmit}>
                        <h5 className="mb-3">Personal Information</h5>

                        <div className="row g-3">
                            <div className="col-md-6">
                                <label className="form-label">Age</label>
                                <input
                                    type="number"
                                    name="age"
                                    className="form-control"
                                    value={profileData.age || ""}
                                    onChange={handleChange}
                                    placeholder="Age"
                                />
                            </div>

                            <div className="col-md-6">
                                <label className="form-label">Gender</label>
                                <select
                                    name="gender"
                                    className="form-select"
                                    value={profileData.gender || ""}
                                    onChange={handleChange}
                                >
                                    <option value="">Select Gender</option>
                                    <option value="male">Male</option>
                                    <option value="female">Female</option>
                                    <option value="other">Other</option>
                                </select>
                            </div>

                            <div className="col-md-6">
                                <label className="form-label">Date of Birth</label>
                                <input
                                    type="date"
                                    name="dob"
                                    className="form-control"
                                    value={profileData.dob ? profileData.dob.split("T")[0] : ""}
                                    onChange={handleChange}
                                />
                            </div>

                            <div className="col-md-6">
                                <label className="form-label">Phone Number</label>
                                <input
                                    type="text"
                                    name="phone_number"
                                    className="form-control"
                                    value={profileData.phone_number || ""}
                                    onChange={handleChange}
                                    placeholder="Phone Number"
                                />
                            </div>

                            {/* Student-only fields */}
                            {userData?.role === "student" && (
                                <>
                                    <div className="col-md-6">
                                        <label className="form-label">Parent / Guardian Name</label>
                                        <input
                                            type="text"
                                            name="parent_name"
                                            className="form-control"
                                            value={profileData.parent_name || ""}
                                            onChange={handleChange}
                                            placeholder="Parent / Guardian Name"
                                        />
                                    </div>

                                    <div className="col-md-6">
                                        <label className="form-label">Parent / Guardian Phone</label>
                                        <input
                                            type="text"
                                            name="parent_phone"
                                            className="form-control"
                                            value={profileData.parent_phone || ""}
                                            onChange={handleChange}
                                            placeholder="Parent / Guardian Phone"
                                        />
                                    </div>
                                </>
                            )}
                        </div>

                        <div className="mt-4 d-flex justify-content-end">
                            <button type="submit" className="btn btn-primary">
                                Save Changes
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>

        </div>
    );
};

export default Profile;
