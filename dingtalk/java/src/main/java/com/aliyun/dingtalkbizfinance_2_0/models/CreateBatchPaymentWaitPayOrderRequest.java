// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class CreateBatchPaymentWaitPayOrderRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>dingxxx</p>
     */
    @NameInMap("orgId")
    public String orgId;

    /**
     * <strong>example:</strong>
     * <p>xxabc</p>
     */
    @NameInMap("outBizNo")
    public String outBizNo;

    @NameInMap("payerAccountDTO")
    public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO payerAccountDTO;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("paymentDetailList")
    public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList paymentDetailList;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("paymentOrderTitle")
    public String paymentOrderTitle;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("paymentUserId")
    public String paymentUserId;

    @NameInMap("remark")
    public String remark;

    @NameInMap("usage")
    public String usage;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("userId")
    public String userId;

    public static CreateBatchPaymentWaitPayOrderRequest build(java.util.Map<String, ?> map) throws Exception {
        CreateBatchPaymentWaitPayOrderRequest self = new CreateBatchPaymentWaitPayOrderRequest();
        return TeaModel.build(map, self);
    }

    public CreateBatchPaymentWaitPayOrderRequest setOrgId(String orgId) {
        this.orgId = orgId;
        return this;
    }
    public String getOrgId() {
        return this.orgId;
    }

    public CreateBatchPaymentWaitPayOrderRequest setOutBizNo(String outBizNo) {
        this.outBizNo = outBizNo;
        return this;
    }
    public String getOutBizNo() {
        return this.outBizNo;
    }

    public CreateBatchPaymentWaitPayOrderRequest setPayerAccountDTO(CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO payerAccountDTO) {
        this.payerAccountDTO = payerAccountDTO;
        return this;
    }
    public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO getPayerAccountDTO() {
        return this.payerAccountDTO;
    }

    public CreateBatchPaymentWaitPayOrderRequest setPaymentDetailList(CreateBatchPaymentWaitPayOrderRequestPaymentDetailList paymentDetailList) {
        this.paymentDetailList = paymentDetailList;
        return this;
    }
    public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList getPaymentDetailList() {
        return this.paymentDetailList;
    }

    public CreateBatchPaymentWaitPayOrderRequest setPaymentOrderTitle(String paymentOrderTitle) {
        this.paymentOrderTitle = paymentOrderTitle;
        return this;
    }
    public String getPaymentOrderTitle() {
        return this.paymentOrderTitle;
    }

    public CreateBatchPaymentWaitPayOrderRequest setPaymentUserId(String paymentUserId) {
        this.paymentUserId = paymentUserId;
        return this;
    }
    public String getPaymentUserId() {
        return this.paymentUserId;
    }

    public CreateBatchPaymentWaitPayOrderRequest setRemark(String remark) {
        this.remark = remark;
        return this;
    }
    public String getRemark() {
        return this.remark;
    }

    public CreateBatchPaymentWaitPayOrderRequest setUsage(String usage) {
        this.usage = usage;
        return this;
    }
    public String getUsage() {
        return this.usage;
    }

    public CreateBatchPaymentWaitPayOrderRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

    public static class CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO extends TeaModel {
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

        public static CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO self = new CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setAccountName(String accountName) {
            this.accountName = accountName;
            return this;
        }
        public String getAccountName() {
            return this.accountName;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setBankBranchCode(String bankBranchCode) {
            this.bankBranchCode = bankBranchCode;
            return this;
        }
        public String getBankBranchCode() {
            return this.bankBranchCode;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setBankBranchName(String bankBranchName) {
            this.bankBranchName = bankBranchName;
            return this;
        }
        public String getBankBranchName() {
            return this.bankBranchName;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setBankCardNo(String bankCardNo) {
            this.bankCardNo = bankCardNo;
            return this;
        }
        public String getBankCardNo() {
            return this.bankCardNo;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setBankCode(String bankCode) {
            this.bankCode = bankCode;
            return this;
        }
        public String getBankCode() {
            return this.bankCode;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setBankName(String bankName) {
            this.bankName = bankName;
            return this;
        }
        public String getBankName() {
            return this.bankName;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO extends TeaModel {
        @NameInMap("accountType")
        public String accountType;

        @NameInMap("bankOpenDTO")
        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO bankOpenDTO;

        @NameInMap("enterpriseAccountCode")
        public String enterpriseAccountCode;

        public static CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO self = new CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO setAccountType(String accountType) {
            this.accountType = accountType;
            return this;
        }
        public String getAccountType() {
            return this.accountType;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO setBankOpenDTO(CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO bankOpenDTO) {
            this.bankOpenDTO = bankOpenDTO;
            return this;
        }
        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTOBankOpenDTO getBankOpenDTO() {
            return this.bankOpenDTO;
        }

        public CreateBatchPaymentWaitPayOrderRequestPayerAccountDTO setEnterpriseAccountCode(String enterpriseAccountCode) {
            this.enterpriseAccountCode = enterpriseAccountCode;
            return this;
        }
        public String getEnterpriseAccountCode() {
            return this.enterpriseAccountCode;
        }

    }

    public static class CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO extends TeaModel {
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

        public static CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO self = new CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO setAccountName(String accountName) {
            this.accountName = accountName;
            return this;
        }
        public String getAccountName() {
            return this.accountName;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO setBankBranchCode(String bankBranchCode) {
            this.bankBranchCode = bankBranchCode;
            return this;
        }
        public String getBankBranchCode() {
            return this.bankBranchCode;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO setBankCardNo(String bankCardNo) {
            this.bankCardNo = bankCardNo;
            return this;
        }
        public String getBankCardNo() {
            return this.bankCardNo;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO setBankName(String bankName) {
            this.bankName = bankName;
            return this;
        }
        public String getBankName() {
            return this.bankName;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO extends TeaModel {
        @NameInMap("bankOpenDTO")
        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO bankOpenDTO;

        public static CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO self = new CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO setBankOpenDTO(CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO bankOpenDTO) {
            this.bankOpenDTO = bankOpenDTO;
            return this;
        }
        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTOBankOpenDTO getBankOpenDTO() {
            return this.bankOpenDTO;
        }

    }

    public static class CreateBatchPaymentWaitPayOrderRequestPaymentDetailList extends TeaModel {
        @NameInMap("amount")
        public String amount;

        @NameInMap("payeeAccountDTO")
        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO payeeAccountDTO;

        @NameInMap("remark")
        public String remark;

        @NameInMap("subOutBizNo")
        public String subOutBizNo;

        @NameInMap("usage")
        public String usage;

        public static CreateBatchPaymentWaitPayOrderRequestPaymentDetailList build(java.util.Map<String, ?> map) throws Exception {
            CreateBatchPaymentWaitPayOrderRequestPaymentDetailList self = new CreateBatchPaymentWaitPayOrderRequestPaymentDetailList();
            return TeaModel.build(map, self);
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList setAmount(String amount) {
            this.amount = amount;
            return this;
        }
        public String getAmount() {
            return this.amount;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList setPayeeAccountDTO(CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO payeeAccountDTO) {
            this.payeeAccountDTO = payeeAccountDTO;
            return this;
        }
        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailListPayeeAccountDTO getPayeeAccountDTO() {
            return this.payeeAccountDTO;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList setRemark(String remark) {
            this.remark = remark;
            return this;
        }
        public String getRemark() {
            return this.remark;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList setSubOutBizNo(String subOutBizNo) {
            this.subOutBizNo = subOutBizNo;
            return this;
        }
        public String getSubOutBizNo() {
            return this.subOutBizNo;
        }

        public CreateBatchPaymentWaitPayOrderRequestPaymentDetailList setUsage(String usage) {
            this.usage = usage;
            return this;
        }
        public String getUsage() {
            return this.usage;
        }

    }

}
