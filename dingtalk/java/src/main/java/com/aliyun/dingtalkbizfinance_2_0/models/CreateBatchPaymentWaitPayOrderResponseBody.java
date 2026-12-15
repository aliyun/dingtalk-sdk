// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class CreateBatchPaymentWaitPayOrderResponseBody extends TeaModel {
    @NameInMap("errorCode")
    public String errorCode;

    @NameInMap("errorMsg")
    public String errorMsg;

    @NameInMap("result")
    public CreateBatchPaymentWaitPayOrderResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static CreateBatchPaymentWaitPayOrderResponseBody build(java.util.Map<String, ?> map) throws Exception {
        CreateBatchPaymentWaitPayOrderResponseBody self = new CreateBatchPaymentWaitPayOrderResponseBody();
        return TeaModel.build(map, self);
    }

    public CreateBatchPaymentWaitPayOrderResponseBody setErrorCode(String errorCode) {
        this.errorCode = errorCode;
        return this;
    }
    public String getErrorCode() {
        return this.errorCode;
    }

    public CreateBatchPaymentWaitPayOrderResponseBody setErrorMsg(String errorMsg) {
        this.errorMsg = errorMsg;
        return this;
    }
    public String getErrorMsg() {
        return this.errorMsg;
    }

    public CreateBatchPaymentWaitPayOrderResponseBody setResult(CreateBatchPaymentWaitPayOrderResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public CreateBatchPaymentWaitPayOrderResponseBodyResult getResult() {
        return this.result;
    }

    public CreateBatchPaymentWaitPayOrderResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList extends TeaModel {
        @NameInMap("amount")
        public String amount;

        @NameInMap("orderNo")
        public String orderNo;

        @NameInMap("status")
        public String status;

        @NameInMap("subOutBizNo")
        public String subOutBizNo;

        public static CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList self = new CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList setAmount(String amount) {
            this.amount = amount;
            return this;
        }
        public String getAmount() {
            return this.amount;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList setOrderNo(String orderNo) {
            this.orderNo = orderNo;
            return this;
        }
        public String getOrderNo() {
            return this.orderNo;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList setSubOutBizNo(String subOutBizNo) {
            this.subOutBizNo = subOutBizNo;
            return this;
        }
        public String getSubOutBizNo() {
            return this.subOutBizNo;
        }

    }

    public static class CreateBatchPaymentWaitPayOrderResponseBodyResult extends TeaModel {
        @NameInMap("amount")
        public String amount;

        @NameInMap("orderNo")
        public String orderNo;

        @NameInMap("outBizNo")
        public String outBizNo;

        @NameInMap("status")
        public String status;

        @NameInMap("subOrderList")
        public java.util.List<CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList> subOrderList;

        @NameInMap("totalCount")
        public Long totalCount;

        public static CreateBatchPaymentWaitPayOrderResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderResponseBodyResult self = new CreateBatchPaymentWaitPayOrderResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResult setAmount(String amount) {
            this.amount = amount;
            return this;
        }
        public String getAmount() {
            return this.amount;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResult setOrderNo(String orderNo) {
            this.orderNo = orderNo;
            return this;
        }
        public String getOrderNo() {
            return this.orderNo;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResult setOutBizNo(String outBizNo) {
            this.outBizNo = outBizNo;
            return this;
        }
        public String getOutBizNo() {
            return this.outBizNo;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResult setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResult setSubOrderList(java.util.List<CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList> subOrderList) {
            this.subOrderList = subOrderList;
            return this;
        }
        public java.util.List<CreateBatchPaymentWaitPayOrderResponseBodyResultSubOrderList> getSubOrderList() {
            return this.subOrderList;
        }

        public CreateBatchPaymentWaitPayOrderResponseBodyResult setTotalCount(Long totalCount) {
            this.totalCount = totalCount;
            return this;
        }
        public Long getTotalCount() {
            return this.totalCount;
        }

    }

}
