# Copyright 2023 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either expressed or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Retrieves Google Analytics settings and saves them to BigQuery."""

import json
import logging
import os
import sys

import humps

from google import auth
from google.api_core import exceptions
from google.api_core import retry
from google.analytics.admin import AnalyticsAdminServiceClient
from google.analytics.admin_v1alpha.types import ListPropertiesRequest
from google.analytics.admin_v1alpha.types import DataStream
from google.protobuf.json_format import MessageToDict
from google.cloud import bigquery

logging.basicConfig(level=logging.INFO,
                    format="%(levelname)s %(name)s: %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout)],
                    force=True)
logger = logging.getLogger(__name__)
# Construct a BigQuery client object.
bigquery_client = bigquery.Client()


GA_SCOPES = ['https://www.googleapis.com/auth/analytics.readonly']
DATASET_ID = 'analytics_settings_database'


class AnalyticsAdminServiceClientWithRetry(AnalyticsAdminServiceClient):
  """Analytics Admin API client with retry logic for rate limit errors."""

  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    self._retry = retry.Retry(
        initial=1.0,
        maximum=10.0,
        multiplier=2.0,
        deadline=30.0, 
    )
  
  def execute_with_retry(self, func, *args, **kwargs):
    """Executes a function with retry logic."""
    try:
      response = func(retry=self._retry, *args, **kwargs)
      logger.info(f"Executed {func.__name__} successfully")
      return response
    except exceptions.ServiceUnavailable as e:
      logger.error(f"Service unavailable error: {e}")
      raise
    except Exception as e:
      logger.error(f"An unexpected error occurred: {e}")
      raise
  
  def list_account_summaries(self, request=None, **kwargs):
    """Lists account summaries with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_account_summaries, request, **kwargs)
  
  def list_accounts(self, request=None, **kwargs):
    """Lists accounts with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_accounts, request, **kwargs)
  
  def list_properties(self, request=None, **kwargs):
    """Lists properties with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_properties, request, **kwargs)

  def list_data_streams(self, request=None, **kwargs):
    """Lists data streams with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_data_streams, request, **kwargs)

  def list_measurement_protocol_secrets(self, request=None, **kwargs):
    """Lists measurement protocol secrets with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_measurement_protocol_secrets, request, **kwargs)
  
  def list_conversion_events(self, request=None, **kwargs):
    """Lists conversion events with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_conversion_events, request, **kwargs)
  
  def list_custom_dimensions(self, request=None, **kwargs):
    """Lists custom dimensions with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_custom_dimensions, request, **kwargs)
  
  def list_custom_metrics(self, request=None, **kwargs):
    """Lists custom metrics with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_custom_metrics, request, **kwargs)

  def list_google_ads_links(self, request=None, **kwargs):
    """Lists Google Ads links with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_google_ads_links, request, **kwargs)
  
  def list_firebase_links(self, request=None, **kwargs):
    """Lists Firebase links with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_firebase_links, request, **kwargs)
  
  def get_data_retention_settings(self, request=None, **kwargs):
    """Gets data retention settings with retry logic for rate limit errors."""
    return self.execute_with_retry(super().get_data_retention_settings, request, **kwargs)

  def get_google_signals_settings(self, request=None, **kwargs):
    """Gets Google Signals settings with retry logic for rate limit errors."""
    return self.execute_with_retry(super().get_google_signals_settings, request, **kwargs)

  def get_attribution_settings(self, request=None, **kwargs):
    """Gets attribution settings with retry logic for rate limit errors."""
    return self.execute_with_retry(super().get_attribution_settings, request, **kwargs)

  def list_event_create_rules(self, request=None, **kwargs):
    """Lists event create rules with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_event_create_rules, request, **kwargs)

  def get_enhanced_measurement_settings(self, request=None, **kwargs):
    """Gets enhanced measurement settings with retry logic for rate limit errors."""
    return self.execute_with_retry(super().get_enhanced_measurement_settings, request, **kwargs)

  def list_sk_ad_network_conversion_value_schemas(self, request=None, **kwargs):
    """Lists SK Ad Network Conversion Value Schemas with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_sk_ad_network_conversion_value_schemas, request, **kwargs)

  def list_display_video360_advertiser_links(self, request=None, **kwargs):
    """Lists DV360 advertiser links with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_display_video360_advertiser_links, request, **kwargs)

  def list_display_video360_advertiser_link_proposals(self, request=None, **kwargs):
    """Lists DV360 advertiser link proposals with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_display_video360_advertiser_link_proposals, request, **kwargs)

  def list_search_ads360_links(self, request=None, **kwargs):
    """Lists SA360 advertiser links with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_search_ads360_links, request, **kwargs)

  def list_big_query_links(self, request=None, **kwargs):
    """Lists BigQuery links with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_big_query_links, request, **kwargs)

  def list_audiences(self, request=None, **kwargs):
    """Lists audiences with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_audiences, request, **kwargs)

  def list_expanded_data_sets(self, request=None, **kwargs):
    """Lists expanded data sets with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_expanded_data_sets, request, **kwargs)

  def list_channel_groups(self, request=None, **kwargs):
    """Lists channel groups with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_channel_groups, request, **kwargs)

  def list_ad_sense_links(self, request=None, **kwargs):
    """Lists AdSense links with retry logic for rate limit errors."""
    return self.execute_with_retry(super().list_ad_sense_links, request, **kwargs)

  


def ga_settings_download(event):
  """Retrieve GA settings and save them to a series of BigQuery Tables.

  Args:
    event (dict): Event payload.

  Returns:
    A string indicating that the settings were downloaded.
  """

  # Get GA4 entitity settings.
  lists = {}
  logger.info('Started the execution..')
  lists |= list_ga4_resources()  
  
  dataset = bigquery_client.dataset(DATASET_ID)
  for key in lists:
    data = lists[key]
    if data:
      # Create newline delimited JSON file to to loaded into BigQuery.
      with open('/tmp/data.json', 'w') as json_file:
        for resource in data:
          json.dump(resource, json_file)
          json_file.write('\n')
      json_file.close()
      r = open('/tmp/data.json', 'rb')
      # Create load job.
      job_config = bigquery.LoadJobConfig()
      job_config.source_format = bigquery.SourceFormat.NEWLINE_DELIMITED_JSON
      table = dataset.table(key)
      try:
        load_job = bigquery_client.load_table_from_file(
          r, table, job_config=job_config)
        # Load the data into BigQuery.
        result = load_job.result()
        logger.info(result)
      except Exception as e:
        logger.error(f"Error occurred while loading data into BigQuery table {table.name}: {e}")
        if 'load_job' in locals():
          logger.error(f"Load job errors: {load_job.errors}")
          logger.error(f"Load job result: {load_job.error_result}")
        raise
      # Delete the temporary file.
      os.remove('/tmp/data.json')
  logger.info('GA settings import complete')
  return 'success'


def list_ga4_resources():
  """Get a dictionary of GA4 entity settings based on type.

  Returns:
    A dictionary of GA4 resource lists.
  """
  resources = {
      'ga4_account_summaries': [],
      'ga4_accounts': [],
      'ga4_properties': [],
      'ga4_data_streams': [],
      'ga4_measurement_protocol_secrets': [],
      'ga4_conversion_events': [],
      'ga4_custom_dimensions': [],
      'ga4_custom_metrics': [],
      'ga4_dv360_link_proposals': [],
      'ga4_dv360_links': [],
      'ga4_firebase_links': [],
      'ga4_google_ads_links': [],
      'ga4_audiences': [],
      'ga4_enhanced_measurement_settings': [],
      'ga4_sa360_links': [],
      'ga4_bigquery_links': [],
      'ga4_expanded_data_sets': [],
      'ga4_channel_groups': [],
      'ga4_adsense_links': [],
      'ga4_event_create_rules': [],
      'ga4_sk_ad_network_conversion_value_schemas': []
  }
  source_credentials, _ = auth.default(scopes=GA_SCOPES)
  admin_api = AnalyticsAdminServiceClientWithRetry(credentials=source_credentials)
  # Account summaries
  for account_summary in admin_api.list_account_summaries(
    request={'page_size': 200}):
    summaries_dict = humps.decamelize(MessageToDict(account_summary._pb))
    resources['ga4_account_summaries'].append(summaries_dict)
  # Accounts
  for account in admin_api.list_accounts(request={'page_size': 200}):
    account_dict = humps.decamelize(MessageToDict(account._pb))
    resources['ga4_accounts'].append(account_dict)
  # Properties
  for account_summary in resources['ga4_account_summaries']:
    prop_request = ListPropertiesRequest(
        filter=f"ancestor:{account_summary['account']}",
        page_size=200)
    # Settings specific to properties
    for prop in admin_api.list_properties(prop_request):
      property_dict = humps.decamelize(MessageToDict(prop._pb))
      # Set data retention settings for each property
      data_retention_settings = admin_api.get_data_retention_settings(
          name=(prop.name + '/dataRetentionSettings'))
      data_retention_dict = humps.decamelize(
        MessageToDict(data_retention_settings._pb))
      property_dict['data_sharing_settings'] = data_retention_dict
      # Set Google Signals settings for each property
      google_signals_settings = admin_api.get_google_signals_settings(
          name=(prop.name + '/googleSignalsSettings'))
      google_signals_dict = humps.decamelize(
        MessageToDict(google_signals_settings._pb))
      property_dict['google_signals_settings'] = google_signals_dict
      # Set Attribution settings for each property
      attribution_settings = admin_api.get_attribution_settings(
          name=(prop.name + '/attributionSettings'))
      attribution_dict = humps.decamelize(
        MessageToDict(attribution_settings._pb))
      property_dict['attribution_settings'] = attribution_dict
      # Append property to list of properties
      resources['ga4_properties'].append(property_dict)
    # Settings below the property level
    for property_summary in account_summary['property_summaries']:
      property_path = property_summary['property']
      property_display_name = property_summary['display_name']
      # Data streams
      for data_stream in admin_api.list_data_streams(
          request={'parent': property_path, 'page_size': 200}):
        data_stream_dict = format_resource_dict(
          data_stream, property_path, property_display_name)
        # Measurement protocol secrets
        for mps in admin_api.list_measurement_protocol_secrets(
            parent=data_stream.name):
          mps_dict = format_resource_dict(
            mps, property_path, property_display_name)
          mps_dict['type'] = DataStream.DataStreamType(data_stream.type_).name
          mps_dict['stream_name'] = data_stream.name
          resources['ga4_measurement_protocol_secrets'].append(mps_dict)
        # Event Create Rules
        for ecr in admin_api.list_event_create_rules(
        request={'page_size': 200, 'parent': data_stream.name}):
          resource_dict = format_resource_dict(
            resource, property_path, property_display_name)
          resource_dict['type'] = DataStream.DataStreamType(data_stream.type_).name
          resource_dict['stream_name'] = data_stream.name
          resources['ga4_event_create_rules'].append(resource_dict)
        if DataStream.DataStreamType(data_stream.type_).name == 'WEB_DATA_STREAM':
          # Enhanced measurement settings
          ems = admin_api.get_enhanced_measurement_settings(
            name=data_stream.name + '/enhancedMeasurementSettings')
          ems_dict = format_resource_dict(
            ems, property_path, property_display_name)
          ems_dict['stream_name'] = data_stream.name
          resources['ga4_enhanced_measurement_settings'].append(ems_dict)
        if DataStream.DataStreamType(data_stream.type_).name == 'IOS_APP_DATA_STREAM':
          # SK Ad Network Conversion Value Schema settings
          for resource in admin_api.list_sk_ad_network_conversion_value_schemas(
            request={'page_size': 200, 'parent': data_stream.name}):
            resource_dict = format_resource_dict(
              resource, property_path, property_display_name)
            resource_dict['stream_name'] = data_stream.name
            resources['ga4_sk_ad_network_conversion_value_schemas'].append(
              resource_dict)
      # Events
      for event in admin_api.list_conversion_events(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          event, property_path, property_display_name)
        resources['ga4_conversion_events'].append(formatted_dict)
      # Custom dimensions
      for cd in admin_api.list_custom_dimensions(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          cd, property_path, property_display_name)
        resources['ga4_custom_dimensions'].append(formatted_dict)
      # Custom metrics
      for cm in admin_api.list_custom_metrics(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          cm, property_path, property_display_name)
        resources['ga4_custom_metrics'].append(formatted_dict)
      # Google ads links
      for link in admin_api.list_google_ads_links(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          link, property_path, property_display_name)
        resources['ga4_google_ads_links'].append(formatted_dict)
      # Firebase links
      for link in admin_api.list_firebase_links(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          link, property_path, property_display_name)
        resources['ga4_firebase_links'].append(formatted_dict)
      # DV360 advertiser links
      for link in admin_api.list_display_video360_advertiser_links(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          link, property_path, property_display_name)
        resources['ga4_dv360_links'].append(formatted_dict)
      # DV360 advertiser link proposals
      for proposal in (
          admin_api.list_display_video360_advertiser_link_proposals(
              request={'parent': property_path, 'page_size': 200})):
        formatted_dict = format_resource_dict(
          proposal, property_path, property_display_name)
        resources['ga4_dv360_link_proposals'].append(formatted_dict)
      # SA360 advertiser links
      for link in admin_api.list_search_ads360_links(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          link, property_path, property_display_name)
        resources['ga4_sa360_links'].append(formatted_dict)
      # BigQuery links
      for link in admin_api.list_big_query_links(
          request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          link, property_path, property_display_name)
        resources['ga4_bigquery_links'].append(formatted_dict)
      # Audiences 
      for audience in admin_api.list_audiences(
      request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          audience, property_path, property_display_name)
        if 'filter_clauses' in formatted_dict:
          string_clauses = json.dumps(formatted_dict['filter_clauses'])
          formatted_dict['filter_clauses'] = string_clauses
        resources['ga4_audiences'].append(formatted_dict)
      # Expanded Data Sets 
      for data_set in admin_api.list_expanded_data_sets(
      request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          data_set, property_path, property_display_name)
        if 'dimension_ilter_expression' in formatted_dict:
          string_clauses = json.dumps(
            formatted_dict['dimension_ilter_expression'])
          formatted_dict['dimension_ilter_expression'] = string_clauses
        resources['ga4_expanded_data_sets'].append(formatted_dict)
      # Custom Channel Groups
      for resource in admin_api.list_channel_groups(
      request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
          resource, property_path, property_display_name)
        if 'grouping_rule' in formatted_dict:
          string_clauses = json.dumps(formatted_dict['grouping_rule'])
          formatted_dict['grouping_rule'] = string_clauses
        resources['ga4_channel_groups'].append(formatted_dict)
      # AdSense Links
      for resource in admin_api.list_ad_sense_links(
      request={'parent': property_path, 'page_size': 200}):
        formatted_dict = format_resource_dict(
        resource, property_path, property_display_name)
        resources['ga4_adsense_links'].append(formatted_dict)
  return resources
  
def format_resource_dict(data, property_path, property_display_name):
  data_dict = humps.decamelize(MessageToDict(data._pb))
  data_dict['property'] = property_path
  data_dict['property_display_name'] = property_display_name
  return data_dict
