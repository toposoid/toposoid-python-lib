'''
  Copyright (C) 2025  Linked Ideal LLC.[https://linked-ideal.com/]
 
  This program is free software: you can redistribute it and/or modify
  it under the terms of the GNU Affero General Public License as
  published by the Free Software Foundation, version 3.
 
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  GNU Affero General Public License for more details.
 
  You should have received a copy of the GNU Affero General Public License
  along with this program.  If not, see <http://www.gnu.org/licenses/>.
'''

import httpx

from ToposoidCommon.model import KeyValueStoreInfo, TransversalState
from fastapi.encoders import jsonable_encoder
from pydantic import parse_obj_as
import os

READ_TIMEOUT = 30.0

class InMemoryDbUtils():

    def setData(self, keyValueStoreInfo:KeyValueStoreInfo, transversalState: TransversalState):
        transversalStateJson = str(jsonable_encoder(transversalState)).replace("'", "\"")
        requestJson = str(jsonable_encoder(keyValueStoreInfo)).replace("'", "\"")
        requestHeaders = {'Content-type': 'application/json', 'X_TOPOSOID_TRANSVERSAL_STATE': transversalStateJson}
        url =  f'http://{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_HOST"]}:{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_PORT"]}/setData'
        httpx.post(url , data=requestJson, headers=requestHeaders, timeout=httpx.Timeout(10.0, read=READ_TIMEOUT))      
        
    def getData(self, keyValueStoreInfo:KeyValueStoreInfo, transversalState: TransversalState):
        transversalStateJson = str(jsonable_encoder(transversalState)).replace("'", "\"")
        requestJson = str(jsonable_encoder(keyValueStoreInfo)).replace("'", "\"")
        requestHeaders = {'Content-type': 'application/json', 'X_TOPOSOID_TRANSVERSAL_STATE': transversalStateJson}
        url =  f'http://{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_HOST"]}:{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_PORT"]}/getData'
        response = httpx.post(url , data=requestJson, headers=requestHeaders, timeout=httpx.Timeout(10.0, read=READ_TIMEOUT))      
        keyValueStoreInfo = parse_obj_as(KeyValueStoreInfo, response.json())
        return keyValueStoreInfo
    
    def removeData(self, keyValueStoreInfo:KeyValueStoreInfo, transversalState: TransversalState):
        transversalStateJson = str(jsonable_encoder(transversalState)).replace("'", "\"")
        requestJson = str(jsonable_encoder(keyValueStoreInfo)).replace("'", "\"")
        requestHeaders = {'Content-type': 'application/json', 'X_TOPOSOID_TRANSVERSAL_STATE': transversalStateJson}
        url =  f'http://{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_HOST"]}:{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_PORT"]}/removeData'
        httpx.post(url , data=requestJson, headers=requestHeaders, timeout=httpx.Timeout(10.0, read=READ_TIMEOUT))      

    def checkAPIToken(self, transversalState: TransversalState):        
        keyValueStoreInfo = self.getData(KeyValueStoreInfo(identifier=transversalState.userId, key="TOPOSOID_API_TOKEN", value=""), transversalState)
        #transversalStateJson = str(jsonable_encoder(transversalState)).replace("'", "\"")        
        #keyValueStoreInfo = KeyValueStoreInfo(identifier=transversalState.userId, key="TOPOSOID_API_TOKEN", value="")
        #requestJson = str(jsonable_encoder(keyValueStoreInfo)).replace("'", "\"")
        #requestHeaders = {'Content-type': 'application/json', 'X_TOPOSOID_TRANSVERSAL_STATE': transversalStateJson}
        #url =  f'http://{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_HOST"]}:{os.environ["TOPOSOID_IN_MEMORY_DB_WEB_PORT"]}/getData'
        #response = httpx.post(url , data=requestJson, headers=requestHeaders, timeout=httpx.Timeout(10.0, read=READ_TIMEOUT))      
        #keyValueStoreInfo = parse_obj_as(KeyValueStoreInfo, response.json())
        return keyValueStoreInfo.value == transversalState.csrfToken
