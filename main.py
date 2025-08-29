#!/usr/bin/env python3
"""
Kopf operator for handling gooddata.com/v1/Example custom resources.
"""

import logging
import kopf
import datetime


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@kopf.on.startup()
def configure(settings: kopf.OperatorSettings, **kwargs):
    """
    Startup handler that runs when the operator starts.
    Configure global operator settings here.
    """
    logger.info("Starting the gooddata.com/v1/Example operator")
    
    # Configure the operator settings
    settings.posting.level = logging.INFO
    settings.watching.connect_timeout = 1 * 60  # 1 minute
    settings.watching.server_timeout = 10 * 60  # 10 minutes


@kopf.on.create('gooddata.com', 'v1', 'examples')
def create_example(meta, spec, status, logger, **kwargs):
    """
    Handler for create events on gooddata.com/v1/Example resources.
    """
    name = meta.get('name')
    namespace = meta.get('namespace')
    logger.info(f"Creating Example resource: {name} in namespace: {namespace}")
    
    # Log the spec for debugging
    logger.info(f"Resource spec: {spec}")
    
    # Example: Add your custom logic here
    # For instance, you might create other Kubernetes resources,
    # call external APIs, update ConfigMaps, etc.
    
    # Return status that will be added to the resource
    return {
        'message': f'Example {name} has been created successfully',
        'phase': 'Created',
        'createdAt': datetime.datetime.now(datetime.timezone.utc).isoformat()
    }


@kopf.on.resume('gooddata.com', 'v1', 'examples')
def resume_example(meta, spec, status, logger, **kwargs):
    """
    Handler for resume events on gooddata.com/v1/Example resources.
    This runs when the operator restarts and finds existing resources.
    """
    name = meta.get('name')
    namespace = meta.get('namespace')
    logger.info(f"Resuming Example resource: {name} in namespace: {namespace}")
    
    # Check current status and perform any necessary reconciliation
    current_phase = status.get('create_example', {}).get('phase', 'Unknown')
    logger.info(f"Current phase: {current_phase}")
    
    # Example: Perform reconciliation logic here
    # You might check if external resources still exist,
    # verify configurations, etc.
    
    return {
        'message': f'Example {name} has been resumed successfully',
        'phase': 'Resumed',
        'resumedAt': datetime.datetime.now(datetime.timezone.utc).isoformat()
    }


@kopf.on.update('gooddata.com', 'v1', 'examples')
def update_example(meta, spec, status, old, new, diff, logger, **kwargs):
    """
    Handler for update events on gooddata.com/v1/Example resources.
    """
    name = meta.get('name')
    namespace = meta.get('namespace')
    logger.info(f"Updating Example resource: {name} in namespace: {namespace}")
    logger.info(f"Changes detected: {diff}")
    
    # Example: Handle updates to the resource
    # You can inspect the 'diff' to see what changed
    
    return {
        'message': f'Example {name} has been updated successfully',
        'phase': 'Updated',
        'updatedAt': datetime.datetime.now(datetime.timezone.utc).isoformat()
    }


@kopf.on.delete('gooddata.com', 'v1', 'examples')
def delete_example(meta, spec, status, logger, **kwargs):
    """
    Handler for delete events on gooddata.com/v1/Example resources.
    """
    name = meta.get('name')
    namespace = meta.get('namespace')
    logger.info(f"Deleting Example resource: {name} in namespace: {namespace}")
    
    # Example: Cleanup logic here
    # Remove any external resources that were created,
    # clean up ConfigMaps, Secrets, etc.
    
    logger.info(f"Example {name} has been deleted successfully")


if __name__ == '__main__':
    kopf.run()
