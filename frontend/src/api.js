import axios from 'axios';

const API_BASE_URL = 'http://localhost:5001/api';

export const processVideo = async (url, interval = 5) => {
    try {
        const response = await axios.post(`${API_BASE_URL}/process`, { url, interval });
        return response.data;
    } catch (error) {
        throw error.response ? error.response.data : error;
    }
};

export const checkHealth = async () => {
    try {
        const response = await axios.get(`${API_BASE_URL}/health`);
        return response.data;
    } catch (error) {
        console.error("Health check failed", error);
        return { status: 'unhealthy' };
    }
};
