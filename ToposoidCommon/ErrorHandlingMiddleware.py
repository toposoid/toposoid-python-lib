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

from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import traceback
from fastapi.encoders import jsonable_encoder
from .model import StatusInfo, TransversalState
from .InMemoryDbUtils import InMemoryDbUtils
from .LogUtils import LogUtils

LOG = LogUtils(__name__)
IN_MEMORY_DB_UTILS = InMemoryDbUtils()

class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        header_value = request.headers.get("X_TOPOSOID_TRANSVERSAL_STATE") or request.headers.get("X-TOPOSOID-TRANSVERSAL-STATE") or ""
        try:
            if header_value:
                transversalState = TransversalState.parse_raw(header_value.replace("'", "\""))
                if not IN_MEMORY_DB_UTILS.checkAPIToken(transversalState):
                    raise Exception("An invalid Token was detected.")                               
            else:
                raise Exception("An invalid TransversalState was detected.")                           
            response: Response = await call_next(request)
            if response.status_code != 200:
                LOG.error(f"StatusCode:{response.status_code}", transversalState)
                response = JSONResponse(content=jsonable_encoder(StatusInfo(status="ERROR", message=f"StatusCode:{response.status_code}")), status_code=response.status_code)
        except Exception as e:
            if header_value:
                try:
                    transversalState = TransversalState.parse_raw(header_value.replace("'", "\""))
                except Exception:
                    transversalState = TransversalState(userId="ambiguous", username="", roleId=0, csrfToken = "")                    
            else:    
                transversalState = TransversalState(userId="ambiguous", username="", roleId=0, csrfToken = "")
            LOG.error(e, transversalState)
            LOG.error(traceback.format_exc(), transversalState)
            response = JSONResponse(content=jsonable_encoder(StatusInfo(status="ERROR", message=traceback.format_exc())),status_code=500)

        return response