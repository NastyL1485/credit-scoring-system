import axios from "axios";

const API_URL = "http://localhost:8000";

export async function createApplication(applicationData) {
  const response = await axios.post(`${API_URL}/applications/`, applicationData);
  return response.data;
}

export async function getApplications() {
  const response = await axios.get(`${API_URL}/applications/`);
  return response.data;
}
