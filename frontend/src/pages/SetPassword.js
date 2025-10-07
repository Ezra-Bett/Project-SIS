// src/pages/SetPassword.js
import React, { useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";

function SetPassword() {
    const { uid, token } = useParams();
    const navigate = useNavigate();

    const [password1, setPassword1] = useState("");
    const [password2, setPassword2] = useState("");
    const [message, setMessage] = useState("");
    const [messageType, setMessageType] = useState(""); // success or danger

    const handleSubmit = async (e) => {
        e.preventDefault();

        if (password1 !== password2) {
            setMessage("❌ Passwords do not match!");
            setMessageType("danger");
            return;
        }

        try {
            await axios.post("http://127.0.0.1:8000/api/users/set-password/", {
                uidb64: uid,
                token,
                password: password1,
            });
            setMessage("✅ Password set successfully! Redirecting to login...");
            setMessageType("success");
            setTimeout(() => navigate("/"), 2000);
        } catch (err) {
            setMessage("❌ Failed to set password. The link may be invalid or expired.");
            setMessageType("danger");
        }
    };

    return (
        <div className="d-flex justify-content-center align-items-center vh-100 bg-light">
            <div className="card shadow-lg p-4" style={{ maxWidth: "400px", width: "100%" }}>
                <h3 className="text-center mb-4">Set Your Password</h3>

                {message && (
                    <div className={`alert alert-${messageType} text-center`} role="alert">
                        {message}
                    </div>
                )}

                <form onSubmit={handleSubmit}>
                    <div className="mb-3">
                        <label className="form-label">New Password</label>
                        <input
                            type="password"
                            className="form-control"
                            value={password1}
                            onChange={(e) => setPassword1(e.target.value)}
                            required
                        />
                    </div>

                    <div className="mb-3">
                        <label className="form-label">Confirm Password</label>
                        <input
                            type="password"
                            className="form-control"
                            value={password2}
                            onChange={(e) => setPassword2(e.target.value)}
                            required
                        />
                    </div>

                    <button type="submit" className="btn btn-primary w-100">
                        Set Password
                    </button>
                </form>
            </div>
        </div>
    );
}

export default SetPassword;
