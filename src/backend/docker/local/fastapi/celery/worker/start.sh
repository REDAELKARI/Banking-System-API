#!/bin/bash

set -o errexit

set -o nounset

set -o pipefail

exec watchfiles --filter python celery.__main__.main --args '-A src.backend.app.core.celery_app worker -Q banky_tasks -l INFO'
