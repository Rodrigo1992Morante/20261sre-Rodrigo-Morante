import unittest
from unittest.mock import MagicMock, patch
import pandas as pd
import json
from io import BytesIO

# Import the logic to be tested
# (Adding src to path for the test)
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from transform import transform_bronze_to_silver

class TestETLIdempotency(unittest.TestCase):

    @patch('transform.get_s3_client')
    def test_transformation_deduplication(self, mock_get_s3):
        # Setup mock S3
        mock_s3 = MagicMock()
        mock_get_s3.return_value = mock_s3
        
        # Mock data in Bronze (with a duplicate order_id)
        mock_orders = [
            {"order_id": "1", "customer_id": "c1", "order_status": "delivered"},
            {"order_id": "1", "customer_id": "c1", "order_status": "shipped"}, # Duplicate ID, newer status
            {"order_id": "2", "customer_id": "c2", "order_status": "delivered"}
        ]
        
        # Mock list_objects_v2
        mock_s3.list_objects_v2.return_value = {
            'Contents': [{'Key': 'orders/f1.json'}, {'Key': 'orders/f2.json'}, {'Key': 'orders/f3.json'}]
        }
        
        # Mock get_object for each file
        def side_effect(Bucket, Key):
            idx = int(Key.replace('orders/f', '').replace('.json', '')) - 1
            return {'Body': BytesIO(json.dumps(mock_orders[idx]).encode('utf-8'))}
            
        mock_s3.get_object.side_effect = side_effect
        
        # Capture the output of put_object to Silver
        captured_data = []
        def capture_put(Bucket, Key, Body):
            if Bucket == 'silver':
                captured_data.append(pd.read_parquet(BytesIO(Body)))
        
        mock_s3.put_object.side_effect = capture_put
        
        # Run transformation
        transform_bronze_to_silver()
        
        # Assertions
        self.assertEqual(len(captured_data), 1)
        result_df = captured_data[0]
        
        # Should have 2 unique orders (1 and 2), deduplicated
        self.assertEqual(len(result_df), 2)
        self.assertIn("1", result_df['order_id'].values)
        self.assertIn("2", result_df['order_id'].values)
        
        # Should have kept the LAST status for order 1
        order_1_status = result_df[result_df['order_id'] == "1"]['order_status'].iloc[0]
        self.assertEqual(order_1_status, "shipped")

if __name__ == '__main__':
    unittest.main()
