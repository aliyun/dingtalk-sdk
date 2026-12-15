// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetVOrgVisibleConfigsResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchGetVOrgVisibleConfigsResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchGetVOrgVisibleConfigsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchGetVOrgVisibleConfigsResponseBody self = new BatchGetVOrgVisibleConfigsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchGetVOrgVisibleConfigsResponseBody setData(java.util.List<BatchGetVOrgVisibleConfigsResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchGetVOrgVisibleConfigsResponseBodyData> getData() {
        return this.data;
    }

    public BatchGetVOrgVisibleConfigsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig extends TeaModel {
        @NameInMap("allowDeptIds")
        public java.util.List<Long> allowDeptIds;

        @NameInMap("allowStaffIds")
        public java.util.List<String> allowStaffIds;

        @NameInMap("selfVisible")
        public Boolean selfVisible;

        public static BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig build(java.util.Map<String, ?> map) throws Exception {
            BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig self = new BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig();
            return TeaModel.build(map, self);
        }

        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig setAllowDeptIds(java.util.List<Long> allowDeptIds) {
            this.allowDeptIds = allowDeptIds;
            return this;
        }
        public java.util.List<Long> getAllowDeptIds() {
            return this.allowDeptIds;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig setAllowStaffIds(java.util.List<String> allowStaffIds) {
            this.allowStaffIds = allowStaffIds;
            return this;
        }
        public java.util.List<String> getAllowStaffIds() {
            return this.allowStaffIds;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig setSelfVisible(Boolean selfVisible) {
            this.selfVisible = selfVisible;
            return this;
        }
        public Boolean getSelfVisible() {
            return this.selfVisible;
        }

    }

    public static class BatchGetVOrgVisibleConfigsResponseBodyDataConfigs extends TeaModel {
        @NameInMap("fromStaffId")
        public String fromStaffId;

        @NameInMap("vOrgNo")
        public String vOrgNo;

        @NameInMap("visibleConfig")
        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig visibleConfig;

        public static BatchGetVOrgVisibleConfigsResponseBodyDataConfigs build(java.util.Map<String, ?> map) throws Exception {
            BatchGetVOrgVisibleConfigsResponseBodyDataConfigs self = new BatchGetVOrgVisibleConfigsResponseBodyDataConfigs();
            return TeaModel.build(map, self);
        }

        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigs setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigs setVOrgNo(String vOrgNo) {
            this.vOrgNo = vOrgNo;
            return this;
        }
        public String getVOrgNo() {
            return this.vOrgNo;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigs setVisibleConfig(BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig visibleConfig) {
            this.visibleConfig = visibleConfig;
            return this;
        }
        public BatchGetVOrgVisibleConfigsResponseBodyDataConfigsVisibleConfig getVisibleConfig() {
            return this.visibleConfig;
        }

    }

    public static class BatchGetVOrgVisibleConfigsResponseBodyData extends TeaModel {
        @NameInMap("configs")
        public java.util.List<BatchGetVOrgVisibleConfigsResponseBodyDataConfigs> configs;

        @NameInMap("errorCode")
        public String errorCode;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("staffId")
        public String staffId;

        @NameInMap("success")
        public Boolean success;

        public static BatchGetVOrgVisibleConfigsResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchGetVOrgVisibleConfigsResponseBodyData self = new BatchGetVOrgVisibleConfigsResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchGetVOrgVisibleConfigsResponseBodyData setConfigs(java.util.List<BatchGetVOrgVisibleConfigsResponseBodyDataConfigs> configs) {
            this.configs = configs;
            return this;
        }
        public java.util.List<BatchGetVOrgVisibleConfigsResponseBodyDataConfigs> getConfigs() {
            return this.configs;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyData setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

        public BatchGetVOrgVisibleConfigsResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
