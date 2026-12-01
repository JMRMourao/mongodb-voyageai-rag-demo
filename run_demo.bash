set -e
source .venv/bin/activate

trap 'kill "$backend_pid" "$frontend_pid" 2>/dev/null || true' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

(cd 02_app_backend && exec bash run_server.bash) &
backend_pid=$!
until curl -fs --max-time 1 http://127.0.0.1:8080/healthcheck > /dev/null; do
    kill -0 "$backend_pid" 2>/dev/null || exit 1
    sleep 0.2
done
(cd 04_app_frontend && exec bash run_streamlit.bash) &
frontend_pid=$!

wait "$backend_pid"
wait "$frontend_pid"
