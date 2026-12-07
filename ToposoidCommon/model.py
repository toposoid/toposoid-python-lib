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

from pydantic import BaseModel, field_validator, model_validator, Field
from typing import List, Dict, Any, Literal, Union
import regex
import json
from fastapi import Form

#Status Information
class StatusInfo(BaseModel):
    status:str
    message:str

class TransversalState(BaseModel):
    userId: str
    roleId: int
    username: str
    csrfToken: str
    
'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.regist.model
'''
class Reference(BaseModel):
    url:str
    surface:str 
    surfaceIndex: int
    isWholeSentence:bool
    originalUrlOrReference:str
    metaInformations:List[str]

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.regist.model
'''
class ImageReference(BaseModel):
    reference:Reference
    x:int
    y:int
    width:int 
    height:int

class TableReference(BaseModel):
    reference:Reference
    skipHeaderRows:int = 0
    skipRowList:List[int] = []
    multiHeaderRows:int = 1 
    sheetNameForExcel:str = "" 


'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.regist.model
'''
class KnowledgeForImage(BaseModel):
    id:str
    imageReference:ImageReference


class KnowledgeForTable(BaseModel):
    id:str
    tableReference:TableReference

class DocumentPageReference(BaseModel):
    pageNo:int
    references:List[str] = []
    tableOfContents:List[str] = []
    headlines:List[str] = []

class KnowledgeForDocument(BaseModel):
    id:str
    filename:str
    url:str
    titleOfTopPage:str

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.regist.model
'''
class Knowledge(BaseModel):
    sentence:str
    lang:str
    extentInfoJson:str
    isNegativeSentence:bool = False
    knowledgeForImages:List[KnowledgeForImage] = []
    knowledgeForTables:List[KnowledgeForTable] = []
    knowledgeForDocument:KnowledgeForDocument = KnowledgeForDocument(id="", filename="", url="", titleOfTopPage="")   
    documentPageReference: DocumentPageReference = DocumentPageReference(pageNo = -1, references = [], tableOfContents = [])

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class KnowledgeFeatureReference(BaseModel):
    id:str 
    featureType:int 
    url:str = ""
    source:str = ""
    featureInputType:int = 0    
    featureExtendedFields:Dict[str, str] = {}

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class LocalContext(BaseModel):
    lang: str
    namedEntities: dict
    rangeExpressions: dict
    categories: dict
    domains: dict
    knowledgeFeatureReferences:List[KnowledgeFeatureReference]
    properNouns: dict

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class PredicateArgumentStructure(BaseModel):
    currentId:int
    parentId:int
    isMainSection:bool
    surface:str
    normalizedName:str
    dependType:str
    caseType:str
    isDenialWord:bool
    isConditionalConnection:bool
    normalizedNameYomi:str
    surfaceYomi:str
    modalityType:str
    parallelType:str
    nodeType:int
    morphemes:List[str]
    caseGroupType: int
    casePhraseId: str
    casePhrase: str

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class KnowledgeBaseNode(BaseModel):
    nodeId:str
    propositionId:str
    sentenceId:str
    predicateArgumentStructure:PredicateArgumentStructure
    localContext:LocalContext

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class KnowledgeBaseEdge(BaseModel):
    sourceId:str
    destinationId:str 
    caseStr:str
    dependType:str
    parallelType:str
    hasInclusion:bool
    logicType:str

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class LocalContextForFeature(BaseModel):
    lang: str
    knowledgeFeatureReferences:List[KnowledgeFeatureReference]

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class KnowledgeBaseSemiGlobalNode(BaseModel):
    sentenceId: str
    propositionId: str
    documentId: str
    sentence: str
    sentenceType:int
    localContextForFeature: LocalContextForFeature

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.model
'''
class KnowledgeBaseGlobalNode(BaseModel):
    documentId: str
    filename:str
    url:str 
    titleOfTopPage:str
    totalPageNum:int

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class MatchedFeatureInfo(BaseModel):
    featureId:str
    featureType:int
    similarity:float

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class MatchedKnowledgeNode(BaseModel):
    propositionId:str
    sentenceId:str 
    nodeId:str 
    caseNameOnEdge:str 
    isDenialWord:bool 
    nodeType: int   
    featureInfo:MatchedFeatureInfo 
    deductionUnit:str
    isNegativeMeaning:bool = False

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class CoveredPropositionNode(BaseModel):    
    terminalId:str
    terminalSurface:str
    terminalUrl:str
    matchedKnowledgeNodes:List[MatchedKnowledgeNode]
    isConfirmed:bool

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class KnowledgeBaseSideInfo(BaseModel):
    propositionId:str
    sentenceId:str
    featureInfoList:List[MatchedFeatureInfo]
    deductionUnits:List[str]
    isNegativeMeaning:bool = False

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class CoveredPropositionEdge(BaseModel):
    sourceNode:CoveredPropositionNode
    destinationNode:CoveredPropositionNode    

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
#class CoveredPropositionResult(BaseModel):
#    #deductionUnit:str
#    propositionId:str 
#    sentenceId:str
#    coveredPropositionEdges:List[CoveredPropositionEdge]
#    #knowledgeBaseSideInfo:List[KnowledgeBaseSideInfo]

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class DeductionResult(BaseModel):
    authenticityType:int
    coveredPropositionEdges:List[CoveredPropositionEdge]
    evidenceKnowledgeList:List[KnowledgeBaseSideInfo]
    deductionPhaseType:int = 1
    
'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class AnalyzedSentenceObject(BaseModel):
    nodeMap:Dict[str, KnowledgeBaseNode]
    edgeList:List[KnowledgeBaseEdge]
    knowledgeBaseSemiGlobalNode:KnowledgeBaseSemiGlobalNode
    deductionResult:DeductionResult

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class DeductionConfiguration(BaseModel):
    actionModeType:int 
    llmModel:str
    llmModelHyperParameters:Dict[str, str] = {}
    maxTargetKnowledgeCount:int=10

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.base
'''
class AnalyzedSentenceObjects(BaseModel):
    analyzedSentenceObjects:List[AnalyzedSentenceObject]
    deductionConfiguration:DeductionConfiguration

class Propositions(BaseModel):
    propositions: List[List[Knowledge]]

class VerifyingEdges(BaseModel):
    propositionId:str 
    sentenceId:str
    coveredPropositionEdges:List[CoveredPropositionEdge] 

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.parser
'''
class InputSentence(BaseModel):
    premise:List[Knowledge] 
    claim:List[Knowledge]



'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.parser
'''
class KnowledgeForParser(BaseModel):
    propositionId:str
    sentenceId:str
    knowledge:Knowledge

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.parser
'''
class InputSentenceForParser(BaseModel):
    premise:List[KnowledgeForParser] 
    claim:List[KnowledgeForParser]
    actionModeType:int


'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.nlp.model
'''
class SingleSentence(BaseModel):
    sentence: str

'''
ref. https://github.com/toposoid/toposoid-knowledgebase-model
com.ideal.linked.toposoid.knowledgebase.nlp.model
'''
class SurfaceInfo(BaseModel):
   surface: str
   index: int 

class DetectedLanguage(BaseModel):
    lang: str

###DOCUMENT-ANALYSIS-SUBSCRIBER###
class Document(BaseModel):
    documentId: str
    filename: str
    url: str 
    size:int

class DocumentRegistration(BaseModel):
    document:Document
    transversalState:TransversalState

###REDIS####
class KeyValueStoreInfo(BaseModel):
    identifier: str
    key: str
    value: str

###MYSQL####
class DocumentAnalysisResultHistoryRecord(BaseModel):
    stateId: int
    documentId: str
    originalFilename: str
    totalSeparatedNumber: int

class KnowledgeRegisterHistoryRecord(BaseModel):
    stateId:int
    documentId:str 
    sequentialNumber:int
    propositionId:str
    sentences:str
    json:str    

class KnowledgeRegisterHistoryCount(BaseModel):
    documentId:str
    count:int

###FEATURE_VECTOR###
#For deleting feature vectors
class FeatureVectorIdentifier(BaseModel):
    superiorId:str
    featureId:str
    sentenceType:int
    lang:str
    superiorType:int
    nonSentenceType: int
    caseGroupType:int


    @field_validator("superiorId", mode='before')
    @classmethod
    def parseSuperiorId(cls, v):
        if not isinstance(v, str):            
            raise ValueError("superiorId is not StringType.")
        return v

    @field_validator("featureId", mode='before')
    @classmethod
    def parseFeatureId(cls, v):
        if not isinstance(v, str):            
            raise ValueError("featureId is not StringType.")
        return v

    @field_validator("sentenceType", mode='before')
    @classmethod
    def parseSentenceType(cls, v):
        if not isinstance(v, int):            
            raise ValueError("sentenceType is not IntType.")
        return v

    @field_validator("lang", mode='before')
    @classmethod
    def parseLang(cls, v):
        if not isinstance(v, str):            
            raise ValueError("lang is not StringType.")
        return v

    @field_validator("superiorType", mode='before')
    @classmethod
    def parseSuperiorType(cls, v):
        if not isinstance(v, int):            
            raise ValueError("superiorType is not IntType.")
        return v

    @field_validator("nonSentenceType", mode='before')
    @classmethod
    def parseNonSentenceType(cls, v):
        if not isinstance(v, int):            
            raise ValueError("nonSentenceType is not IntType.")
        return v

    @field_validator("caseGroupType", mode='before')
    @classmethod
    def parseNonSentenceType(cls, v):
        if not isinstance(v, int):            
            raise ValueError("caseGroupType is not IntType.")
        return v


    @field_validator("superiorId")
    @classmethod
    def isNotEmptyPropositionId(cls, v):
        if not v:
            raise ValueError("propositionId is empty.")
        return v

    @field_validator("featureId")
    @classmethod
    def isNotEmptyFeatureId(cls, v):
        if not v:
            raise ValueError("featureId is empty.")
        return v

    @field_validator("sentenceType")
    @classmethod
    def isNotEmptySentenceType(cls, v):
        if v > 6 or v < -1:
            raise ValueError("sentenceType is invalid.")
        return v

    @field_validator("lang")
    @classmethod
    def isNotEmptyLang(cls, v):
        if not v:
            raise ValueError("lang is empty.")
        if v not in ["ja_JP", "en_US"] and not regex.search(r"^@@_#[0-9]+", v):
            raise ValueError("lang is invalid.")
        return v
    
    @field_validator("superiorType")
    @classmethod
    def isNotEmptySuperiorType(cls, v):
        if v < 0:
            raise ValueError("superiorType is invalid.")
        return v

    @field_validator("nonSentenceType")
    @classmethod
    def isNotEmptyNonSentenceType(cls, v):
        if v < 0:
            raise ValueError("nonSentenceType is invalid.")
        return v

    @field_validator("caseGroupType")
    @classmethod
    def isNotEmptyCaseGroupType(cls, v):
        if v < 0:
            raise ValueError("caseGroupType is invalid.")
        return v

#For searching feature vectors.
class FeatureVectorForUpdate(BaseModel):
    featureVectorIdentifier: FeatureVectorIdentifier
    vector:List[float]

#For feature vector search requests
class SingleFeatureVectorForSearch(BaseModel):
    vector:List[float]
    num:int

#For feature vector search requests
class SingleFeatureVectorForEasySearch(BaseModel):
    vector:List[float]
    num:int
    similarityThreshold:float

#For feature vector search results
class FeatureVectorSearchResult(BaseModel):
    ids:List[FeatureVectorIdentifier]
    similarities:List[float]
    statusInfo:StatusInfo

class PropositionRelation(BaseModel):
    operator:str 
    sourceIndex:int 
    destinationIndex:int

class KnowledgeSentenceSet(BaseModel):
    premiseList:List[Knowledge]
    premiseLogicRelation:List[PropositionRelation]
    claimList:List[Knowledge]
    claimLogicRelation:List[PropositionRelation]


class NormalizedWord(BaseModel):
    word:str

class SynonymList(BaseModel):
    synonyms:List[str]

class FeatureVector(BaseModel):
    vector:List[float]

class SingleImage(BaseModel):
    url:str

class SingleTable(BaseModel):
    url:str

class RegisteredImageContentResult(BaseModel):
    knowledgeForImage:KnowledgeForImage
    statusInfo:StatusInfo
    
class RegisteredTableContentResult(BaseModel):
    knowledgeForTable:KnowledgeForTable
    statusInfo:StatusInfo

class RegisteredDocumentContentResult(BaseModel):
    document:Document
    statusInfo:StatusInfo

class InputImageForSearch(BaseModel):
    imageReference: ImageReference
    similarityThreshold:float

class InputSentenceForSearch(BaseModel):
    sentence:str = Field(description="Text to be searched")
    similarityThreshold:float= Field(description="Similarity threshold. Values ​​equal to or greater than the specified value (0 to 1) are included in the search.")

class InputTableForSearch(BaseModel):
    tableReference: TableReference
    similarityThreshold:float

class SearchResultNode(BaseModel):
    id:str = Field(description="Unique identifier of the node.")
    sentence:str = Field(description="Text identified by an id.") 
    sentenceType:int = Field(description="Sentence attribute (premise or claim).") 
    similarity:float = Field(description="Similarity score to the search target")
    url:str = Field(description="URL for identifying similar data when the search target is an image or table data.")

class SearchResultEdge(BaseModel):
    source:SearchResultNode = Field(description="Source node")
    target:SearchResultNode = Field(description="Target node")
    value:str = Field(description="Relationship")

class SearchResultEdges(BaseModel):
    analyzedEdges:List[SearchResultEdge] = Field(description="List of analyzed edges (relationships)")


'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.frontend
'''
class AnalyzedNode(BaseModel):
    sentence: str 
    assignment: int #com.ideal.linked.toposoid.common.AuthenticityType
    reasons: List[KnowledgeBaseSideInfo]
    status: str 
    isNegativeSentence: bool

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.frontend
'''
class AnalyzedEdge(BaseModel):
    source:AnalyzedNode
    target:AnalyzedNode 
    value:str    

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.frontend
'''
class AnalyzedEdges(BaseModel):
    analyzedEdges:List[AnalyzedEdge]

'''
ref. https://github.com/toposoid/toposoid-deduction-protocol-model
com.ideal.linked.toposoid.protocol.model.frontend
'''
class Evidence(BaseModel):
    documentId:str    
    filename:str
    sentences:List[str] 
    images:List[str]=[]
    tables:List[str]=[]


class KnowledgeLeaf(BaseModel):
    type: Literal["leaf"] = "leaf"
    leaf: KnowledgeSentenceSet

class KnowledgeNode(BaseModel):
    type: Literal["node"] = "node"
    operator: str = Field(..., description="論理演算子 (AND, ORのみ)")
    knowledgeLeft: 'KnowledgeTree'
    knowledgeRight: 'KnowledgeTree'

KnowledgeTree = Union[KnowledgeNode, KnowledgeLeaf]
KnowledgeNode.model_rebuild()


class TargetProblem(BaseModel):
    regulation:KnowledgeTree
    hypothesis:KnowledgeTree


#--------------------------------------------
# Used only with Python And Javascript libraries.
#--------------------------------------------
class UploadContentContext(BaseModel):
    """
        Ref.
            - toposoid-file-upload-facade-web
            - toposoid-mcp-web
            - toposoid-ui
    """
    featureType: int
    url: str
    
    @model_validator(mode="before")
    @classmethod
    def validate_to_json(cls, data: Any) -> Any:
        if isinstance(data, str):
            return json.loads(data)
        return data

    # 💡 フォームデータからこのモデルを生成するためのヘルパー関数を追加
    @classmethod
    def as_form(
        cls,
        featureType: int = Form(...),
        url: str = Form("")
    ):
        return cls(featureType=featureType, url=url)

class UploadResult(BaseModel):
    """
        Ref.
            - toposoid-file-upload-facade-web
            - toposoid-mcp-web
            - toposoid-ui
    """
    id: str
    url: str 
    status: int
