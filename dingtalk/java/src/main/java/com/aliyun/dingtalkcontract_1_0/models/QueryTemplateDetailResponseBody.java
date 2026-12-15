// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class QueryTemplateDetailResponseBody extends TeaModel {
    @NameInMap("result")
    public QueryTemplateDetailResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static QueryTemplateDetailResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryTemplateDetailResponseBody self = new QueryTemplateDetailResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryTemplateDetailResponseBody setResult(QueryTemplateDetailResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public QueryTemplateDetailResponseBodyResult getResult() {
        return this.result;
    }

    public QueryTemplateDetailResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class QueryTemplateDetailResponseBodyResultDataContractNameRule extends TeaModel {
        /**
         * <p>可选规则说明；当前实现不返回内部表达式，该字段通常为空。</p>
         */
        @NameInMap("pattern")
        public String pattern;

        /**
         * <p>SPECIFIED_AT_USE / PRESET_PATTERN。</p>
         */
        @NameInMap("type")
        public String type;

        public static QueryTemplateDetailResponseBodyResultDataContractNameRule build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataContractNameRule self = new QueryTemplateDetailResponseBodyResultDataContractNameRule();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataContractNameRule setPattern(String pattern) {
            this.pattern = pattern;
            return this;
        }
        public String getPattern() {
            return this.pattern;
        }

        public QueryTemplateDetailResponseBodyResultDataContractNameRule setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultDataFilesComponents extends TeaModel {
        /**
         * <p>模板控件 ID。</p>
         */
        @NameInMap("componentId")
        public String componentId;

        /**
         * <p>控件名称。</p>
         */
        @NameInMap("componentName")
        public String componentName;

        /**
         * <p>模板实际控件类型。</p>
         */
        @NameInMap("componentType")
        public String componentType;

        /**
         * <p>模板默认值。</p>
         */
        @NameInMap("defaultValue")
        public String defaultValue;

        /**
         * <p>负责该控件的填写方。</p>
         */
        @NameInMap("fillerId")
        public String fillerId;

        /**
         * <p>是否必填。</p>
         */
        @NameInMap("required")
        public Boolean required;

        public static QueryTemplateDetailResponseBodyResultDataFilesComponents build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataFilesComponents self = new QueryTemplateDetailResponseBodyResultDataFilesComponents();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataFilesComponents setComponentId(String componentId) {
            this.componentId = componentId;
            return this;
        }
        public String getComponentId() {
            return this.componentId;
        }

        public QueryTemplateDetailResponseBodyResultDataFilesComponents setComponentName(String componentName) {
            this.componentName = componentName;
            return this;
        }
        public String getComponentName() {
            return this.componentName;
        }

        public QueryTemplateDetailResponseBodyResultDataFilesComponents setComponentType(String componentType) {
            this.componentType = componentType;
            return this;
        }
        public String getComponentType() {
            return this.componentType;
        }

        public QueryTemplateDetailResponseBodyResultDataFilesComponents setDefaultValue(String defaultValue) {
            this.defaultValue = defaultValue;
            return this;
        }
        public String getDefaultValue() {
            return this.defaultValue;
        }

        public QueryTemplateDetailResponseBodyResultDataFilesComponents setFillerId(String fillerId) {
            this.fillerId = fillerId;
            return this;
        }
        public String getFillerId() {
            return this.fillerId;
        }

        public QueryTemplateDetailResponseBodyResultDataFilesComponents setRequired(Boolean required) {
            this.required = required;
            return this;
        }
        public Boolean getRequired() {
            return this.required;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultDataFiles extends TeaModel {
        /**
         * <p>可通过接口预填的普通控件。</p>
         */
        @NameInMap("components")
        public java.util.List<QueryTemplateDetailResponseBodyResultDataFilesComponents> components;

        /**
         * <p>不含扩展名的文件名称。</p>
         */
        @NameInMap("fileName")
        public String fileName;

        /**
         * <p>文件模板 ID。</p>
         */
        @NameInMap("fileTemplateId")
        public String fileTemplateId;

        public static QueryTemplateDetailResponseBodyResultDataFiles build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataFiles self = new QueryTemplateDetailResponseBodyResultDataFiles();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataFiles setComponents(java.util.List<QueryTemplateDetailResponseBodyResultDataFilesComponents> components) {
            this.components = components;
            return this;
        }
        public java.util.List<QueryTemplateDetailResponseBodyResultDataFilesComponents> getComponents() {
            return this.components;
        }

        public QueryTemplateDetailResponseBodyResultDataFiles setFileName(String fileName) {
            this.fileName = fileName;
            return this;
        }
        public String getFileName() {
            return this.fileName;
        }

        public QueryTemplateDetailResponseBodyResultDataFiles setFileTemplateId(String fileTemplateId) {
            this.fileTemplateId = fileTemplateId;
            return this;
        }
        public String getFileTemplateId() {
            return this.fileTemplateId;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultDataFillers extends TeaModel {
        /**
         * <p>负责的普通控件总数。</p>
         */
        @NameInMap("componentCount")
        public Integer componentCount;

        /**
         * <p>填写顺序。</p>
         */
        @NameInMap("fillOrder")
        public Integer fillOrder;

        /**
         * <p>填写方 ID。</p>
         */
        @NameInMap("fillerId")
        public String fillerId;

        /**
         * <p>填写方类型；历史固定类型统一返回 FIXED_FILLER。</p>
         */
        @NameInMap("fillerType")
        public String fillerType;

        public static QueryTemplateDetailResponseBodyResultDataFillers build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataFillers self = new QueryTemplateDetailResponseBodyResultDataFillers();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataFillers setComponentCount(Integer componentCount) {
            this.componentCount = componentCount;
            return this;
        }
        public Integer getComponentCount() {
            return this.componentCount;
        }

        public QueryTemplateDetailResponseBodyResultDataFillers setFillOrder(Integer fillOrder) {
            this.fillOrder = fillOrder;
            return this;
        }
        public Integer getFillOrder() {
            return this.fillOrder;
        }

        public QueryTemplateDetailResponseBodyResultDataFillers setFillerId(String fillerId) {
            this.fillerId = fillerId;
            return this;
        }
        public String getFillerId() {
            return this.fillerId;
        }

        public QueryTemplateDetailResponseBodyResultDataFillers setFillerType(String fillerType) {
            this.fillerType = fillerType;
            return this;
        }
        public String getFillerType() {
            return this.fillerType;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultDataSignersOrgInfo extends TeaModel {
        /**
         * <p>固定企业签署方主体 ID，可为空。</p>
         */
        @NameInMap("companyId")
        public String companyId;

        /**
         * <p>固定企业签署方名称。</p>
         */
        @NameInMap("orgName")
        public String orgName;

        public static QueryTemplateDetailResponseBodyResultDataSignersOrgInfo build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataSignersOrgInfo self = new QueryTemplateDetailResponseBodyResultDataSignersOrgInfo();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataSignersOrgInfo setCompanyId(String companyId) {
            this.companyId = companyId;
            return this;
        }
        public String getCompanyId() {
            return this.companyId;
        }

        public QueryTemplateDetailResponseBodyResultDataSignersOrgInfo setOrgName(String orgName) {
            this.orgName = orgName;
            return this;
        }
        public String getOrgName() {
            return this.orgName;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultDataSignersSignerInfo extends TeaModel {
        /**
         * <p>固定签署人或经办人的脱敏手机号。</p>
         */
        @NameInMap("psnMobile")
        public String psnMobile;

        /**
         * <p>固定签署人或经办人的姓名。</p>
         */
        @NameInMap("psnName")
        public String psnName;

        /**
         * <p>OA 员工 userId，未提供时为空。</p>
         */
        @NameInMap("userId")
        public String userId;

        public static QueryTemplateDetailResponseBodyResultDataSignersSignerInfo build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataSignersSignerInfo self = new QueryTemplateDetailResponseBodyResultDataSignersSignerInfo();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataSignersSignerInfo setPsnMobile(String psnMobile) {
            this.psnMobile = psnMobile;
            return this;
        }
        public String getPsnMobile() {
            return this.psnMobile;
        }

        public QueryTemplateDetailResponseBodyResultDataSignersSignerInfo setPsnName(String psnName) {
            this.psnName = psnName;
            return this;
        }
        public String getPsnName() {
            return this.psnName;
        }

        public QueryTemplateDetailResponseBodyResultDataSignersSignerInfo setUserId(String userId) {
            this.userId = userId;
            return this;
        }
        public String getUserId() {
            return this.userId;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultDataSigners extends TeaModel {
        /**
         * <p>模板允许的企业印章类型。</p>
         */
        @NameInMap("availableOrgSealTypes")
        public java.util.List<String> availableOrgSealTypes;

        /**
         * <p>模板允许的个人签名类型。</p>
         */
        @NameInMap("availablePsnSealTypes")
        public java.util.List<String> availablePsnSealTypes;

        /**
         * <p>固定企业信息。</p>
         */
        @NameInMap("orgInfo")
        public QueryTemplateDetailResponseBodyResultDataSignersOrgInfo orgInfo;

        /**
         * <p>签署顺序。</p>
         */
        @NameInMap("signOrder")
        public Integer signOrder;

        /**
         * <p>FIXED_SIGNER / SPECIFIED_AT_USE。</p>
         */
        @NameInMap("signerConfigType")
        public String signerConfigType;

        /**
         * <p>签署方 ID。</p>
         */
        @NameInMap("signerId")
        public String signerId;

        /**
         * <p>固定个人或经办人信息，手机号脱敏。</p>
         */
        @NameInMap("signerInfo")
        public QueryTemplateDetailResponseBodyResultDataSignersSignerInfo signerInfo;

        /**
         * <p>PERSONAL / ORGANIZATION。</p>
         */
        @NameInMap("signerType")
        public String signerType;

        public static QueryTemplateDetailResponseBodyResultDataSigners build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultDataSigners self = new QueryTemplateDetailResponseBodyResultDataSigners();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setAvailableOrgSealTypes(java.util.List<String> availableOrgSealTypes) {
            this.availableOrgSealTypes = availableOrgSealTypes;
            return this;
        }
        public java.util.List<String> getAvailableOrgSealTypes() {
            return this.availableOrgSealTypes;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setAvailablePsnSealTypes(java.util.List<String> availablePsnSealTypes) {
            this.availablePsnSealTypes = availablePsnSealTypes;
            return this;
        }
        public java.util.List<String> getAvailablePsnSealTypes() {
            return this.availablePsnSealTypes;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setOrgInfo(QueryTemplateDetailResponseBodyResultDataSignersOrgInfo orgInfo) {
            this.orgInfo = orgInfo;
            return this;
        }
        public QueryTemplateDetailResponseBodyResultDataSignersOrgInfo getOrgInfo() {
            return this.orgInfo;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setSignOrder(Integer signOrder) {
            this.signOrder = signOrder;
            return this;
        }
        public Integer getSignOrder() {
            return this.signOrder;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setSignerConfigType(String signerConfigType) {
            this.signerConfigType = signerConfigType;
            return this;
        }
        public String getSignerConfigType() {
            return this.signerConfigType;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setSignerId(String signerId) {
            this.signerId = signerId;
            return this;
        }
        public String getSignerId() {
            return this.signerId;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setSignerInfo(QueryTemplateDetailResponseBodyResultDataSignersSignerInfo signerInfo) {
            this.signerInfo = signerInfo;
            return this;
        }
        public QueryTemplateDetailResponseBodyResultDataSignersSignerInfo getSignerInfo() {
            return this.signerInfo;
        }

        public QueryTemplateDetailResponseBodyResultDataSigners setSignerType(String signerType) {
            this.signerType = signerType;
            return this;
        }
        public String getSignerType() {
            return this.signerType;
        }

    }

    public static class QueryTemplateDetailResponseBodyResultData extends TeaModel {
        /**
         * <p>模板所属主体 ID。</p>
         */
        @NameInMap("companyId")
        public String companyId;

        /**
         * <p>模板所属主体名称。</p>
         */
        @NameInMap("companyName")
        public String companyName;

        /**
         * <p>合同名称规则。</p>
         */
        @NameInMap("contractNameRule")
        public QueryTemplateDetailResponseBodyResultDataContractNameRule contractNameRule;

        /**
         * <p>专属外部数据源类型，无时为空。</p>
         */
        @NameInMap("externalDataSourceType")
        public String externalDataSourceType;

        /**
         * <p>实际文件来源类型。</p>
         */
        @NameInMap("fileSourceType")
        public String fileSourceType;

        /**
         * <p>文件和普通控件。</p>
         */
        @NameInMap("files")
        public java.util.List<QueryTemplateDetailResponseBodyResultDataFiles> files;

        /**
         * <p>填写方定义。</p>
         */
        @NameInMap("fillers")
        public java.util.List<QueryTemplateDetailResponseBodyResultDataFillers> fillers;

        /**
         * <p>当前发布版本发布时间，毫秒。</p>
         */
        @NameInMap("publishedTime")
        public Long publishedTime;

        /**
         * <p>签署方定义。</p>
         */
        @NameInMap("signers")
        public java.util.List<QueryTemplateDetailResponseBodyResultDataSigners> signers;

        /**
         * <p>模板 ID。</p>
         */
        @NameInMap("templateId")
        public String templateId;

        /**
         * <p>模板名称。</p>
         */
        @NameInMap("templateName")
        public String templateName;

        /**
         * <p>模板实际状态。</p>
         */
        @NameInMap("templateStatus")
        public String templateStatus;

        /**
         * <p>当前发布版本 ID，无发布版本时为空。</p>
         */
        @NameInMap("versionId")
        public String versionId;

        public static QueryTemplateDetailResponseBodyResultData build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResultData self = new QueryTemplateDetailResponseBodyResultData();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResultData setCompanyId(String companyId) {
            this.companyId = companyId;
            return this;
        }
        public String getCompanyId() {
            return this.companyId;
        }

        public QueryTemplateDetailResponseBodyResultData setCompanyName(String companyName) {
            this.companyName = companyName;
            return this;
        }
        public String getCompanyName() {
            return this.companyName;
        }

        public QueryTemplateDetailResponseBodyResultData setContractNameRule(QueryTemplateDetailResponseBodyResultDataContractNameRule contractNameRule) {
            this.contractNameRule = contractNameRule;
            return this;
        }
        public QueryTemplateDetailResponseBodyResultDataContractNameRule getContractNameRule() {
            return this.contractNameRule;
        }

        public QueryTemplateDetailResponseBodyResultData setExternalDataSourceType(String externalDataSourceType) {
            this.externalDataSourceType = externalDataSourceType;
            return this;
        }
        public String getExternalDataSourceType() {
            return this.externalDataSourceType;
        }

        public QueryTemplateDetailResponseBodyResultData setFileSourceType(String fileSourceType) {
            this.fileSourceType = fileSourceType;
            return this;
        }
        public String getFileSourceType() {
            return this.fileSourceType;
        }

        public QueryTemplateDetailResponseBodyResultData setFiles(java.util.List<QueryTemplateDetailResponseBodyResultDataFiles> files) {
            this.files = files;
            return this;
        }
        public java.util.List<QueryTemplateDetailResponseBodyResultDataFiles> getFiles() {
            return this.files;
        }

        public QueryTemplateDetailResponseBodyResultData setFillers(java.util.List<QueryTemplateDetailResponseBodyResultDataFillers> fillers) {
            this.fillers = fillers;
            return this;
        }
        public java.util.List<QueryTemplateDetailResponseBodyResultDataFillers> getFillers() {
            return this.fillers;
        }

        public QueryTemplateDetailResponseBodyResultData setPublishedTime(Long publishedTime) {
            this.publishedTime = publishedTime;
            return this;
        }
        public Long getPublishedTime() {
            return this.publishedTime;
        }

        public QueryTemplateDetailResponseBodyResultData setSigners(java.util.List<QueryTemplateDetailResponseBodyResultDataSigners> signers) {
            this.signers = signers;
            return this;
        }
        public java.util.List<QueryTemplateDetailResponseBodyResultDataSigners> getSigners() {
            return this.signers;
        }

        public QueryTemplateDetailResponseBodyResultData setTemplateId(String templateId) {
            this.templateId = templateId;
            return this;
        }
        public String getTemplateId() {
            return this.templateId;
        }

        public QueryTemplateDetailResponseBodyResultData setTemplateName(String templateName) {
            this.templateName = templateName;
            return this;
        }
        public String getTemplateName() {
            return this.templateName;
        }

        public QueryTemplateDetailResponseBodyResultData setTemplateStatus(String templateStatus) {
            this.templateStatus = templateStatus;
            return this;
        }
        public String getTemplateStatus() {
            return this.templateStatus;
        }

        public QueryTemplateDetailResponseBodyResultData setVersionId(String versionId) {
            this.versionId = versionId;
            return this;
        }
        public String getVersionId() {
            return this.versionId;
        }

    }

    public static class QueryTemplateDetailResponseBodyResult extends TeaModel {
        @NameInMap("data")
        public QueryTemplateDetailResponseBodyResultData data;

        @NameInMap("requestId")
        public String requestId;

        public static QueryTemplateDetailResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            QueryTemplateDetailResponseBodyResult self = new QueryTemplateDetailResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public QueryTemplateDetailResponseBodyResult setData(QueryTemplateDetailResponseBodyResultData data) {
            this.data = data;
            return this;
        }
        public QueryTemplateDetailResponseBodyResultData getData() {
            return this.data;
        }

        public QueryTemplateDetailResponseBodyResult setRequestId(String requestId) {
            this.requestId = requestId;
            return this;
        }
        public String getRequestId() {
            return this.requestId;
        }

    }

}
