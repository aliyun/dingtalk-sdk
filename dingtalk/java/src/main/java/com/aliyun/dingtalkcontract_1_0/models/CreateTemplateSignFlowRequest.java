// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class CreateTemplateSignFlowRequest extends TeaModel {
    /**
     * <p>组织内唯一的业务流程幂等键。</p>
     * <p>This parameter is required.</p>
     */
    @NameInMap("bizFlowId")
    public String bizFlowId;

    /**
     * <p>企业ID（非必填，未传时从系统参数 orgId 转换获取）</p>
     */
    @NameInMap("corpId")
    public String corpId;

    /**
     * <p>按 fillerId 分配动态填写方；固定填写方和发起人本人不允许通过该参数替换身份。</p>
     */
    @NameInMap("fillerAssignments")
    public java.util.List<CreateTemplateSignFlowRequestFillerAssignments> fillerAssignments;

    /**
     * <p>普通控件预填。某填写方有任意预填时必须显式覆盖该方全部必填控件，其任务记为 SKIPPED；不支持表格组。</p>
     */
    @NameInMap("prefillData")
    public java.util.List<CreateTemplateSignFlowRequestPrefillData> prefillData;

    /**
     * <p>请求ID（非必填，用于链路追踪。未传时由服务端自动生成）</p>
     */
    @NameInMap("requestId")
    public String requestId;

    /**
     * <p>名称规则为 SPECIFIED_AT_USE 时必须传入名称。</p>
     */
    @NameInMap("signFlowConfig")
    public CreateTemplateSignFlowRequestSignFlowConfig signFlowConfig;

    /**
     * <p>实际发起人。</p>
     * <p>This parameter is required.</p>
     */
    @NameInMap("signFlowInitiator")
    public CreateTemplateSignFlowRequestSignFlowInitiator signFlowInitiator;

    /**
     * <p>按 signerId 分配动态签署方；固定签署方身份继承模板。</p>
     */
    @NameInMap("signerAssignments")
    public java.util.List<CreateTemplateSignFlowRequestSignerAssignments> signerAssignments;

    /**
     * <p>模板 ID。</p>
     * <p>This parameter is required.</p>
     */
    @NameInMap("templateId")
    public String templateId;

    /**
     * <p>操作人userId（非必填，用于日志追踪）</p>
     */
    @NameInMap("userId")
    public String userId;

    /**
     * <p>调用方读取到的当前发布版本 ID。</p>
     * <p>This parameter is required.</p>
     */
    @NameInMap("versionId")
    public String versionId;

    public static CreateTemplateSignFlowRequest build(java.util.Map<String, ?> map) throws Exception {
        CreateTemplateSignFlowRequest self = new CreateTemplateSignFlowRequest();
        return TeaModel.build(map, self);
    }

    public CreateTemplateSignFlowRequest setBizFlowId(String bizFlowId) {
        this.bizFlowId = bizFlowId;
        return this;
    }
    public String getBizFlowId() {
        return this.bizFlowId;
    }

    public CreateTemplateSignFlowRequest setCorpId(String corpId) {
        this.corpId = corpId;
        return this;
    }
    public String getCorpId() {
        return this.corpId;
    }

    public CreateTemplateSignFlowRequest setFillerAssignments(java.util.List<CreateTemplateSignFlowRequestFillerAssignments> fillerAssignments) {
        this.fillerAssignments = fillerAssignments;
        return this;
    }
    public java.util.List<CreateTemplateSignFlowRequestFillerAssignments> getFillerAssignments() {
        return this.fillerAssignments;
    }

    public CreateTemplateSignFlowRequest setPrefillData(java.util.List<CreateTemplateSignFlowRequestPrefillData> prefillData) {
        this.prefillData = prefillData;
        return this;
    }
    public java.util.List<CreateTemplateSignFlowRequestPrefillData> getPrefillData() {
        return this.prefillData;
    }

    public CreateTemplateSignFlowRequest setRequestId(String requestId) {
        this.requestId = requestId;
        return this;
    }
    public String getRequestId() {
        return this.requestId;
    }

    public CreateTemplateSignFlowRequest setSignFlowConfig(CreateTemplateSignFlowRequestSignFlowConfig signFlowConfig) {
        this.signFlowConfig = signFlowConfig;
        return this;
    }
    public CreateTemplateSignFlowRequestSignFlowConfig getSignFlowConfig() {
        return this.signFlowConfig;
    }

    public CreateTemplateSignFlowRequest setSignFlowInitiator(CreateTemplateSignFlowRequestSignFlowInitiator signFlowInitiator) {
        this.signFlowInitiator = signFlowInitiator;
        return this;
    }
    public CreateTemplateSignFlowRequestSignFlowInitiator getSignFlowInitiator() {
        return this.signFlowInitiator;
    }

    public CreateTemplateSignFlowRequest setSignerAssignments(java.util.List<CreateTemplateSignFlowRequestSignerAssignments> signerAssignments) {
        this.signerAssignments = signerAssignments;
        return this;
    }
    public java.util.List<CreateTemplateSignFlowRequestSignerAssignments> getSignerAssignments() {
        return this.signerAssignments;
    }

    public CreateTemplateSignFlowRequest setTemplateId(String templateId) {
        this.templateId = templateId;
        return this;
    }
    public String getTemplateId() {
        return this.templateId;
    }

    public CreateTemplateSignFlowRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

    public CreateTemplateSignFlowRequest setVersionId(String versionId) {
        this.versionId = versionId;
        return this;
    }
    public String getVersionId() {
        return this.versionId;
    }

    public static class CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo extends TeaModel {
        /**
         * <p>个人手机号（条件必填）</p>
         */
        @NameInMap("psnMobile")
        public String psnMobile;

        /**
         * <p>个人姓名（条件必填）</p>
         */
        @NameInMap("psnName")
        public String psnName;

        /**
         * <p>经办人/个人的 OA 员工 UserID（条件必填，与 psnMobile + psnName 二选一）</p>
         */
        @NameInMap("userId")
        public String userId;

        public static CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo self = new CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo setPsnMobile(String psnMobile) {
            this.psnMobile = psnMobile;
            return this;
        }
        public String getPsnMobile() {
            return this.psnMobile;
        }

        public CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo setPsnName(String psnName) {
            this.psnName = psnName;
            return this;
        }
        public String getPsnName() {
            return this.psnName;
        }

        public CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo setUserId(String userId) {
            this.userId = userId;
            return this;
        }
        public String getUserId() {
            return this.userId;
        }

    }

    public static class CreateTemplateSignFlowRequestFillerAssignments extends TeaModel {
        /**
         * <p>调用方填写任务业务 ID。</p>
         */
        @NameInMap("bizFillTaskId")
        public String bizFillTaskId;

        /**
         * <p>模板填写方 ID。</p>
         */
        @NameInMap("fillerId")
        public String fillerId;

        /**
         * <p>动态填写方未跳过时必填；预填覆盖该方全部必填控件并跳过时可省略，但仍需 fillerId。</p>
         */
        @NameInMap("fillerInfo")
        public CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo fillerInfo;

        public static CreateTemplateSignFlowRequestFillerAssignments build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestFillerAssignments self = new CreateTemplateSignFlowRequestFillerAssignments();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestFillerAssignments setBizFillTaskId(String bizFillTaskId) {
            this.bizFillTaskId = bizFillTaskId;
            return this;
        }
        public String getBizFillTaskId() {
            return this.bizFillTaskId;
        }

        public CreateTemplateSignFlowRequestFillerAssignments setFillerId(String fillerId) {
            this.fillerId = fillerId;
            return this;
        }
        public String getFillerId() {
            return this.fillerId;
        }

        public CreateTemplateSignFlowRequestFillerAssignments setFillerInfo(CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo fillerInfo) {
            this.fillerInfo = fillerInfo;
            return this;
        }
        public CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo getFillerInfo() {
            return this.fillerInfo;
        }

    }

    public static class CreateTemplateSignFlowRequestPrefillDataComponents extends TeaModel {
        /**
         * <p>当前发布版本的控件 ID。</p>
         */
        @NameInMap("componentId")
        public String componentId;

        /**
         * <p>本注册 schema 统一使用字符串：TEXT/IMAGE 传字符串，NUMBER 传十进制字符串（如 123.45），DATE 传 yyyy-MM-dd；禁止 null、对象和数组。后端 Object 字段同时支持 NUMBER 的 JSON 数字，若需在网关保留该形式，应先确认注册平台的联合类型配置。</p>
         */
        @NameInMap("value")
        public String value;

        public static CreateTemplateSignFlowRequestPrefillDataComponents build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestPrefillDataComponents self = new CreateTemplateSignFlowRequestPrefillDataComponents();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestPrefillDataComponents setComponentId(String componentId) {
            this.componentId = componentId;
            return this;
        }
        public String getComponentId() {
            return this.componentId;
        }

        public CreateTemplateSignFlowRequestPrefillDataComponents setValue(String value) {
            this.value = value;
            return this;
        }
        public String getValue() {
            return this.value;
        }

    }

    public static class CreateTemplateSignFlowRequestPrefillData extends TeaModel {
        /**
         * <p>普通控件预填值。</p>
         */
        @NameInMap("components")
        public java.util.List<CreateTemplateSignFlowRequestPrefillDataComponents> components;

        /**
         * <p>当前发布版本引用的文件模板 ID。</p>
         */
        @NameInMap("fileTemplateId")
        public String fileTemplateId;

        public static CreateTemplateSignFlowRequestPrefillData build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestPrefillData self = new CreateTemplateSignFlowRequestPrefillData();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestPrefillData setComponents(java.util.List<CreateTemplateSignFlowRequestPrefillDataComponents> components) {
            this.components = components;
            return this;
        }
        public java.util.List<CreateTemplateSignFlowRequestPrefillDataComponents> getComponents() {
            return this.components;
        }

        public CreateTemplateSignFlowRequestPrefillData setFileTemplateId(String fileTemplateId) {
            this.fileTemplateId = fileTemplateId;
            return this;
        }
        public String getFileTemplateId() {
            return this.fileTemplateId;
        }

    }

    public static class CreateTemplateSignFlowRequestSignFlowConfig extends TeaModel {
        /**
         * <p>兼容字段，本接口忽略；填写任务全部完成或跳过后异步启动签署。</p>
         */
        @NameInMap("autoStart")
        public Boolean autoStart;

        /**
         * <p>兼容字段，本接口忽略；签署顺序继承模板配置。</p>
         */
        @NameInMap("isOrderedSign")
        public Boolean isOrderedSign;

        /**
         * <p>仅当模板名称规则为 SPECIFIED_AT_USE 时必填，最多 512 字符；PRESET_PATTERN 时忽略该字段。</p>
         */
        @NameInMap("signFlowName")
        public String signFlowName;

        public static CreateTemplateSignFlowRequestSignFlowConfig build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestSignFlowConfig self = new CreateTemplateSignFlowRequestSignFlowConfig();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestSignFlowConfig setAutoStart(Boolean autoStart) {
            this.autoStart = autoStart;
            return this;
        }
        public Boolean getAutoStart() {
            return this.autoStart;
        }

        public CreateTemplateSignFlowRequestSignFlowConfig setIsOrderedSign(Boolean isOrderedSign) {
            this.isOrderedSign = isOrderedSign;
            return this;
        }
        public Boolean getIsOrderedSign() {
            return this.isOrderedSign;
        }

        public CreateTemplateSignFlowRequestSignFlowConfig setSignFlowName(String signFlowName) {
            this.signFlowName = signFlowName;
            return this;
        }
        public String getSignFlowName() {
            return this.signFlowName;
        }

    }

    public static class CreateTemplateSignFlowRequestSignFlowInitiator extends TeaModel {
        /**
         * <p>可选；传入时必须与模板所属主体 ID 一致。</p>
         */
        @NameInMap("companyId")
        public String companyId;

        /**
         * <p>可选；传入时必须与模板所属主体名称一致。</p>
         */
        @NameInMap("orgName")
        public String orgName;

        /**
         * <p>经办人/个人发起方的 OA 员工 UserID（必填）</p>
         * <p>This parameter is required.</p>
         */
        @NameInMap("userId")
        public String userId;

        public static CreateTemplateSignFlowRequestSignFlowInitiator build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestSignFlowInitiator self = new CreateTemplateSignFlowRequestSignFlowInitiator();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestSignFlowInitiator setCompanyId(String companyId) {
            this.companyId = companyId;
            return this;
        }
        public String getCompanyId() {
            return this.companyId;
        }

        public CreateTemplateSignFlowRequestSignFlowInitiator setOrgName(String orgName) {
            this.orgName = orgName;
            return this;
        }
        public String getOrgName() {
            return this.orgName;
        }

        public CreateTemplateSignFlowRequestSignFlowInitiator setUserId(String userId) {
            this.userId = userId;
            return this;
        }
        public String getUserId() {
            return this.userId;
        }

    }

    public static class CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo extends TeaModel {
        /**
         * <p>企业ID（详情返回，创建时非必填）</p>
         */
        @NameInMap("companyId")
        public String companyId;

        /**
         * <p>企业名称（条件必填）</p>
         */
        @NameInMap("orgName")
        public String orgName;

        public static CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo self = new CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo setCompanyId(String companyId) {
            this.companyId = companyId;
            return this;
        }
        public String getCompanyId() {
            return this.companyId;
        }

        public CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo setOrgName(String orgName) {
            this.orgName = orgName;
            return this;
        }
        public String getOrgName() {
            return this.orgName;
        }

    }

    public static class CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo extends TeaModel {
        /**
         * <p>个人手机号（条件必填）</p>
         */
        @NameInMap("psnMobile")
        public String psnMobile;

        /**
         * <p>个人姓名（条件必填）</p>
         */
        @NameInMap("psnName")
        public String psnName;

        /**
         * <p>经办人/个人的 OA 员工 UserID（条件必填，与 psnMobile + psnName 二选一）</p>
         */
        @NameInMap("userId")
        public String userId;

        public static CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo self = new CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo setPsnMobile(String psnMobile) {
            this.psnMobile = psnMobile;
            return this;
        }
        public String getPsnMobile() {
            return this.psnMobile;
        }

        public CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo setPsnName(String psnName) {
            this.psnName = psnName;
            return this;
        }
        public String getPsnName() {
            return this.psnName;
        }

        public CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo setUserId(String userId) {
            this.userId = userId;
            return this;
        }
        public String getUserId() {
            return this.userId;
        }

    }

    public static class CreateTemplateSignFlowRequestSignerAssignments extends TeaModel {
        /**
         * <p>调用方签署任务业务 ID。</p>
         */
        @NameInMap("bizTaskId")
        public String bizTaskId;

        /**
         * <p>动态企业签署方必填 orgName；可选 companyId 必须与 orgName 匹配。</p>
         */
        @NameInMap("orgInfo")
        public CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo orgInfo;

        /**
         * <p>模板签署方 ID。</p>
         */
        @NameInMap("signerId")
        public String signerId;

        /**
         * <p>动态签署方必填；OA userId 与 psnMobile + psnName 二选一。</p>
         */
        @NameInMap("signerInfo")
        public CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo signerInfo;

        public static CreateTemplateSignFlowRequestSignerAssignments build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowRequestSignerAssignments self = new CreateTemplateSignFlowRequestSignerAssignments();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowRequestSignerAssignments setBizTaskId(String bizTaskId) {
            this.bizTaskId = bizTaskId;
            return this;
        }
        public String getBizTaskId() {
            return this.bizTaskId;
        }

        public CreateTemplateSignFlowRequestSignerAssignments setOrgInfo(CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo orgInfo) {
            this.orgInfo = orgInfo;
            return this;
        }
        public CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo getOrgInfo() {
            return this.orgInfo;
        }

        public CreateTemplateSignFlowRequestSignerAssignments setSignerId(String signerId) {
            this.signerId = signerId;
            return this;
        }
        public String getSignerId() {
            return this.signerId;
        }

        public CreateTemplateSignFlowRequestSignerAssignments setSignerInfo(CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo signerInfo) {
            this.signerInfo = signerInfo;
            return this;
        }
        public CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo getSignerInfo() {
            return this.signerInfo;
        }

    }

}
