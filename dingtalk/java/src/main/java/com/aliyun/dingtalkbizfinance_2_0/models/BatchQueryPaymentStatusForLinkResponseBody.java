// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class BatchQueryPaymentStatusForLinkResponseBody extends TeaModel {
    @NameInMap("result")
    public BatchQueryPaymentStatusForLinkResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static BatchQueryPaymentStatusForLinkResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchQueryPaymentStatusForLinkResponseBody self = new BatchQueryPaymentStatusForLinkResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchQueryPaymentStatusForLinkResponseBody setResult(BatchQueryPaymentStatusForLinkResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public BatchQueryPaymentStatusForLinkResponseBodyResult getResult() {
        return this.result;
    }

    public BatchQueryPaymentStatusForLinkResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO extends TeaModel {
        @NameInMap("accountName")
        public String accountName;

        @NameInMap("bankBranchCode")
        public String bankBranchCode;

        @NameInMap("bankCardNo")
        public String bankCardNo;

        @NameInMap("bankName")
        public String bankName;

        @NameInMap("type")
        public String type;

        public static BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO self = new BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO();
            return TeaModel.build(map, self);
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO setAccountName(String accountName) {
            this.accountName = accountName;
            return this;
        }
        public String getAccountName() {
            return this.accountName;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO setBankBranchCode(String bankBranchCode) {
            this.bankBranchCode = bankBranchCode;
            return this;
        }
        public String getBankBranchCode() {
            return this.bankBranchCode;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO setBankCardNo(String bankCardNo) {
            this.bankCardNo = bankCardNo;
            return this;
        }
        public String getBankCardNo() {
            return this.bankCardNo;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO setBankName(String bankName) {
            this.bankName = bankName;
            return this;
        }
        public String getBankName() {
            return this.bankName;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo extends TeaModel {
        @NameInMap("bankOpenDTO")
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO bankOpenDTO;

        public static BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo self = new BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo();
            return TeaModel.build(map, self);
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo setBankOpenDTO(BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO bankOpenDTO) {
            this.bankOpenDTO = bankOpenDTO;
            return this;
        }
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfoBankOpenDTO getBankOpenDTO() {
            return this.bankOpenDTO;
        }

    }

    public static class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO extends TeaModel {
        @NameInMap("accountName")
        public String accountName;

        @NameInMap("bankBranchCode")
        public String bankBranchCode;

        @NameInMap("bankBranchName")
        public String bankBranchName;

        @NameInMap("bankCardNo")
        public String bankCardNo;

        @NameInMap("bankCode")
        public String bankCode;

        @NameInMap("bankName")
        public String bankName;

        @NameInMap("type")
        public String type;

        public static BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO self = new BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO();
            return TeaModel.build(map, self);
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setAccountName(String accountName) {
            this.accountName = accountName;
            return this;
        }
        public String getAccountName() {
            return this.accountName;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setBankBranchCode(String bankBranchCode) {
            this.bankBranchCode = bankBranchCode;
            return this;
        }
        public String getBankBranchCode() {
            return this.bankBranchCode;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setBankBranchName(String bankBranchName) {
            this.bankBranchName = bankBranchName;
            return this;
        }
        public String getBankBranchName() {
            return this.bankBranchName;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setBankCardNo(String bankCardNo) {
            this.bankCardNo = bankCardNo;
            return this;
        }
        public String getBankCardNo() {
            return this.bankCardNo;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setBankCode(String bankCode) {
            this.bankCode = bankCode;
            return this;
        }
        public String getBankCode() {
            return this.bankCode;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setBankName(String bankName) {
            this.bankName = bankName;
            return this;
        }
        public String getBankName() {
            return this.bankName;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo extends TeaModel {
        @NameInMap("accountType")
        public String accountType;

        @NameInMap("bankOpenDTO")
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO bankOpenDTO;

        public static BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo self = new BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo();
            return TeaModel.build(map, self);
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo setAccountType(String accountType) {
            this.accountType = accountType;
            return this;
        }
        public String getAccountType() {
            return this.accountType;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo setBankOpenDTO(BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO bankOpenDTO) {
            this.bankOpenDTO = bankOpenDTO;
            return this;
        }
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfoBankOpenDTO getBankOpenDTO() {
            return this.bankOpenDTO;
        }

    }

    public static class BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList extends TeaModel {
        @NameInMap("amount")
        public String amount;

        @NameInMap("corpId")
        public String corpId;

        @NameInMap("instanceId")
        public String instanceId;

        @NameInMap("orderNo")
        public String orderNo;

        @NameInMap("payeeAccountInfo")
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo payeeAccountInfo;

        @NameInMap("payerAccountInfo")
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo payerAccountInfo;

        @NameInMap("paymentStatus")
        public String paymentStatus;

        @NameInMap("remark")
        public String remark;

        @NameInMap("source")
        public String source;

        @NameInMap("subOutBizNo")
        public String subOutBizNo;

        public static BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList self = new BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList();
            return TeaModel.build(map, self);
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setAmount(String amount) {
            this.amount = amount;
            return this;
        }
        public String getAmount() {
            return this.amount;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setCorpId(String corpId) {
            this.corpId = corpId;
            return this;
        }
        public String getCorpId() {
            return this.corpId;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setInstanceId(String instanceId) {
            this.instanceId = instanceId;
            return this;
        }
        public String getInstanceId() {
            return this.instanceId;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setOrderNo(String orderNo) {
            this.orderNo = orderNo;
            return this;
        }
        public String getOrderNo() {
            return this.orderNo;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setPayeeAccountInfo(BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo payeeAccountInfo) {
            this.payeeAccountInfo = payeeAccountInfo;
            return this;
        }
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayeeAccountInfo getPayeeAccountInfo() {
            return this.payeeAccountInfo;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setPayerAccountInfo(BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo payerAccountInfo) {
            this.payerAccountInfo = payerAccountInfo;
            return this;
        }
        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderListPayerAccountInfo getPayerAccountInfo() {
            return this.payerAccountInfo;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setPaymentStatus(String paymentStatus) {
            this.paymentStatus = paymentStatus;
            return this;
        }
        public String getPaymentStatus() {
            return this.paymentStatus;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setRemark(String remark) {
            this.remark = remark;
            return this;
        }
        public String getRemark() {
            return this.remark;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setSource(String source) {
            this.source = source;
            return this;
        }
        public String getSource() {
            return this.source;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList setSubOutBizNo(String subOutBizNo) {
            this.subOutBizNo = subOutBizNo;
            return this;
        }
        public String getSubOutBizNo() {
            return this.subOutBizNo;
        }

    }

    public static class BatchQueryPaymentStatusForLinkResponseBodyResult extends TeaModel {
        @NameInMap("corpId")
        public String corpId;

        @NameInMap("instanceId")
        public String instanceId;

        @NameInMap("mainOrderNo")
        public String mainOrderNo;

        @NameInMap("mainOrderStatus")
        public String mainOrderStatus;

        @NameInMap("subOrderList")
        public java.util.List<BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList> subOrderList;

        public static BatchQueryPaymentStatusForLinkResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryPaymentStatusForLinkResponseBodyResult self = new BatchQueryPaymentStatusForLinkResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResult setCorpId(String corpId) {
            this.corpId = corpId;
            return this;
        }
        public String getCorpId() {
            return this.corpId;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResult setInstanceId(String instanceId) {
            this.instanceId = instanceId;
            return this;
        }
        public String getInstanceId() {
            return this.instanceId;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResult setMainOrderNo(String mainOrderNo) {
            this.mainOrderNo = mainOrderNo;
            return this;
        }
        public String getMainOrderNo() {
            return this.mainOrderNo;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResult setMainOrderStatus(String mainOrderStatus) {
            this.mainOrderStatus = mainOrderStatus;
            return this;
        }
        public String getMainOrderStatus() {
            return this.mainOrderStatus;
        }

        public BatchQueryPaymentStatusForLinkResponseBodyResult setSubOrderList(java.util.List<BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList> subOrderList) {
            this.subOrderList = subOrderList;
            return this;
        }
        public java.util.List<BatchQueryPaymentStatusForLinkResponseBodyResultSubOrderList> getSubOrderList() {
            return this.subOrderList;
        }

    }

}
