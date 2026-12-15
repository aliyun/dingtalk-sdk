// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class CreateTemplateSignFlowResponseBody extends TeaModel {
    @NameInMap("result")
    public CreateTemplateSignFlowResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static CreateTemplateSignFlowResponseBody build(java.util.Map<String, ?> map) throws Exception {
        CreateTemplateSignFlowResponseBody self = new CreateTemplateSignFlowResponseBody();
        return TeaModel.build(map, self);
    }

    public CreateTemplateSignFlowResponseBody setResult(CreateTemplateSignFlowResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public CreateTemplateSignFlowResponseBodyResult getResult() {
        return this.result;
    }

    public CreateTemplateSignFlowResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class CreateTemplateSignFlowResponseBodyResultData extends TeaModel {
        /**
         * <p>调用方业务流程 ID。</p>
         */
        @NameInMap("bizFlowId")
        public String bizFlowId;

        /**
         * <p>模板所属主体 ID。</p>
         */
        @NameInMap("companyId")
        public String companyId;

        /**
         * <p>流程创建时间，毫秒。</p>
         */
        @NameInMap("createTime")
        public Long createTime;

        /**
         * <p>签署流程 ID。</p>
         */
        @NameInMap("signFlowId")
        public String signFlowId;

        /**
         * <p>首次创建固定返回 filling；相同 bizFlowId 重试时返回已有流程的当前状态。</p>
         */
        @NameInMap("signFlowStatus")
        public String signFlowStatus;

        /**
         * <p>模板 ID。</p>
         */
        @NameInMap("templateId")
        public String templateId;

        /**
         * <p>实际使用版本 ID。</p>
         */
        @NameInMap("versionId")
        public String versionId;

        public static CreateTemplateSignFlowResponseBodyResultData build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowResponseBodyResultData self = new CreateTemplateSignFlowResponseBodyResultData();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowResponseBodyResultData setBizFlowId(String bizFlowId) {
            this.bizFlowId = bizFlowId;
            return this;
        }
        public String getBizFlowId() {
            return this.bizFlowId;
        }

        public CreateTemplateSignFlowResponseBodyResultData setCompanyId(String companyId) {
            this.companyId = companyId;
            return this;
        }
        public String getCompanyId() {
            return this.companyId;
        }

        public CreateTemplateSignFlowResponseBodyResultData setCreateTime(Long createTime) {
            this.createTime = createTime;
            return this;
        }
        public Long getCreateTime() {
            return this.createTime;
        }

        public CreateTemplateSignFlowResponseBodyResultData setSignFlowId(String signFlowId) {
            this.signFlowId = signFlowId;
            return this;
        }
        public String getSignFlowId() {
            return this.signFlowId;
        }

        public CreateTemplateSignFlowResponseBodyResultData setSignFlowStatus(String signFlowStatus) {
            this.signFlowStatus = signFlowStatus;
            return this;
        }
        public String getSignFlowStatus() {
            return this.signFlowStatus;
        }

        public CreateTemplateSignFlowResponseBodyResultData setTemplateId(String templateId) {
            this.templateId = templateId;
            return this;
        }
        public String getTemplateId() {
            return this.templateId;
        }

        public CreateTemplateSignFlowResponseBodyResultData setVersionId(String versionId) {
            this.versionId = versionId;
            return this;
        }
        public String getVersionId() {
            return this.versionId;
        }

    }

    public static class CreateTemplateSignFlowResponseBodyResult extends TeaModel {
        @NameInMap("data")
        public CreateTemplateSignFlowResponseBodyResultData data;

        @NameInMap("requestId")
        public String requestId;

        public static CreateTemplateSignFlowResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            CreateTemplateSignFlowResponseBodyResult self = new CreateTemplateSignFlowResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public CreateTemplateSignFlowResponseBodyResult setData(CreateTemplateSignFlowResponseBodyResultData data) {
            this.data = data;
            return this;
        }
        public CreateTemplateSignFlowResponseBodyResultData getData() {
            return this.data;
        }

        public CreateTemplateSignFlowResponseBodyResult setRequestId(String requestId) {
            this.requestId = requestId;
            return this;
        }
        public String getRequestId() {
            return this.requestId;
        }

    }

}
