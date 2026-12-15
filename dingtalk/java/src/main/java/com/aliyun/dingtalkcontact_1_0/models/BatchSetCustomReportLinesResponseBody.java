// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetCustomReportLinesResponseBody extends TeaModel {
    @NameInMap("data")
    public java.util.List<BatchSetCustomReportLinesResponseBodyData> data;

    @NameInMap("result")
    public Boolean result;

    public static BatchSetCustomReportLinesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchSetCustomReportLinesResponseBody self = new BatchSetCustomReportLinesResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchSetCustomReportLinesResponseBody setData(java.util.List<BatchSetCustomReportLinesResponseBodyData> data) {
        this.data = data;
        return this;
    }
    public java.util.List<BatchSetCustomReportLinesResponseBodyData> getData() {
        return this.data;
    }

    public BatchSetCustomReportLinesResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

    public static class BatchSetCustomReportLinesResponseBodyData extends TeaModel {
        @NameInMap("errorCode")
        public String errorCode;

        @NameInMap("errorMsg")
        public String errorMsg;

        @NameInMap("managerStaffId")
        public String managerStaffId;

        @NameInMap("staffId")
        public String staffId;

        @NameInMap("success")
        public Boolean success;

        public static BatchSetCustomReportLinesResponseBodyData build(java.util.Map<String, ?> map) throws Exception {
            BatchSetCustomReportLinesResponseBodyData self = new BatchSetCustomReportLinesResponseBodyData();
            return TeaModel.build(map, self);
        }

        public BatchSetCustomReportLinesResponseBodyData setErrorCode(String errorCode) {
            this.errorCode = errorCode;
            return this;
        }
        public String getErrorCode() {
            return this.errorCode;
        }

        public BatchSetCustomReportLinesResponseBodyData setErrorMsg(String errorMsg) {
            this.errorMsg = errorMsg;
            return this;
        }
        public String getErrorMsg() {
            return this.errorMsg;
        }

        public BatchSetCustomReportLinesResponseBodyData setManagerStaffId(String managerStaffId) {
            this.managerStaffId = managerStaffId;
            return this;
        }
        public String getManagerStaffId() {
            return this.managerStaffId;
        }

        public BatchSetCustomReportLinesResponseBodyData setStaffId(String staffId) {
            this.staffId = staffId;
            return this;
        }
        public String getStaffId() {
            return this.staffId;
        }

        public BatchSetCustomReportLinesResponseBodyData setSuccess(Boolean success) {
            this.success = success;
            return this;
        }
        public Boolean getSuccess() {
            return this.success;
        }

    }

}
