// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetVOrgVisibleConfigsResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchSetVOrgVisibleConfigsResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchSetVOrgVisibleConfigsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchSetVOrgVisibleConfigsResponseBody self = new BatchSetVOrgVisibleConfigsResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchSetVOrgVisibleConfigsResponseBody setData(java.util.List<BatchSetVOrgVisibleConfigsResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchSetVOrgVisibleConfigsResponseBodyData> getData() {
        return this.data;
    }

    public BatchSetVOrgVisibleConfigsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchSetVOrgVisibleConfigsResponseBodyData extends TeaModel {
        @NameInMap("errorCode")
        public String errorCode;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("fromStaffId")
        public String fromStaffId;

        @NameInMap("staffId")
        public String staffId;

        @NameInMap("success")
        public Boolean success;

        @NameInMap("vOrgNo")
        public String vOrgNo;

        public static BatchSetVOrgVisibleConfigsResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchSetVOrgVisibleConfigsResponseBodyData self = new BatchSetVOrgVisibleConfigsResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchSetVOrgVisibleConfigsResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchSetVOrgVisibleConfigsResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchSetVOrgVisibleConfigsResponseBodyData setFromStaffId(String fromStaffId) {
            this.fromStaffId = fromStaffId;
            return this;
        }
        public String getFromStaffId() {
            return this.fromStaffId;
        }

        public BatchSetVOrgVisibleConfigsResponseBodyData setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

        public BatchSetVOrgVisibleConfigsResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

        public BatchSetVOrgVisibleConfigsResponseBodyData setVOrgNo(String vOrgNo) {
            this.vOrgNo = vOrgNo;
            return this;
        }
        public String getVOrgNo() {
            return this.vOrgNo;
        }

    }

}
