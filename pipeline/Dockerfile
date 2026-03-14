FROM python:3.13.11-slim

# copying this uv from another docker image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/


# creating a variable for the working directory so that it can be changed or manipulated at a single point instead of specifying it at multiple points in the code

# Creating the variable
ENV APP_DIR=/app

# assigning it to the working directory
WORKDIR ${APP_DIR}

# adding the working directory to the PATH variable so that "uv" commands can be run from anywhere in the container
ENV PATH="$APP_DIR/.venv/bin:$PATH"

# copying the dependency files to the working directory so that they can be synced and installed
COPY pyproject.toml .python-version uv.lock ./

# syncing the dependencies specified in the pyproject.toml file and the uv.lock file to install them in the container
RUN uv sync --locked 

# copying the pipeline.py file to the working directory so that it can be executed when the container is run
COPY pipeline.py .

# specifying the command to run when the container is executed, which is to run the pipeline.py file using python
ENTRYPOINT ["python", "pipeline.py"]