// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetCustomReportLinesResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchGetCustomReportLinesResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchGetCustomReportLinesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchGetCustomReportLinesResponseBody self = new BatchGetCustomReportLinesResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchGetCustomReportLinesResponseBody setData(java.util.List<BatchGetCustomReportLinesResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchGetCustomReportLinesResponseBodyData> getData() {
        return this.data;
    }

    public BatchGetCustomReportLinesResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchGetCustomReportLinesResponseBodyData extends TeaModel {
        @NameInMap("errorCode")
        public String errorCode;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("managerStaffId")
        public String managerStaffId;

        @NameInMap("managerStaffIds")
        public java.util.List<String> managerStaffIds;

        @NameInMap("staffId")
        public String staffId;

        @NameInMap("success")
        public Boolean success;

        public static BatchGetCustomReportLinesResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchGetCustomReportLinesResponseBodyData self = new BatchGetCustomReportLinesResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchGetCustomReportLinesResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchGetCustomReportLinesResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchGetCustomReportLinesResponseBodyData setManagerStaffId(String managerStaffId) {
            this.managerStaffId = managerStaffId;
            return this;
        }
        public String getManagerStaffId() {
            return this.managerStaffId;
        }

        public BatchGetCustomReportLinesResponseBodyData setManagerStaffIds(java.util.List<String> managerStaffIds) {
            this.managerStaffIds = managerStaffIds;
            return this;
        }
        public java.util.List<String> getManagerStaffIds() {
            return this.managerStaffIds;
        }

        public BatchGetCustomReportLinesResponseBodyData setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

        public BatchGetCustomReportLinesResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
