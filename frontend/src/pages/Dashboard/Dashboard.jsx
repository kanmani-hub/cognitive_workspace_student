
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const [logoutMessage, setLogoutMessage] = useState("");

  async function handleLogout() {
    try {
      await logout();

      navigate("/login", {
        replace: true,
        state: {
          message: "You have successfully logged out.",
        },
      });
    } catch (error) {
      // The AuthContext clears the local session in its finally block.
      navigate("/login", {
        replace: true,
        state: {
          message: "Your local session was cleared, but server logout could not be confirmed.",
        },
      });
    }
  }

  return (
    <div style={{ padding: "30px" }}>
      <h1>Welcome to Cognitive Workspace</h1>

      <p>Your dashboard is ready.</p>

      <p>
        Logged-in user: {user?.email || "Authenticated user"}
      </p>

      <button onClick={handleLogout}>
        Logout
      </button>

      {logoutMessage && <p>{logoutMessage}</p>}
    </div>
  );
}

export default Dashboard;
