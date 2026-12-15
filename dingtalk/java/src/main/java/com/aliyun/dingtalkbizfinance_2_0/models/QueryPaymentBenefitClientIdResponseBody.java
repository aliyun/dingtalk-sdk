// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class QueryPaymentBenefitClientIdResponseBody extends TeaModel {
    @NameInMap("arguments")
    public String arguments;

    @NameInMap("errorCode")
    public String errorCode;

    @NameInMap("errorMsg")
    public String errorMsg;

    @NameInMap("result")
    public QueryPaymentBenefitClientIdResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static QueryPaymentBenefitClientIdResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QueryPaymentBenefitClientIdResponseBody self = new QueryPaymentBenefitClientIdResponseBody();
        return TeaModel.build(map, self);
    }

    public QueryPaymentBenefitClientIdResponseBody setArguments(String arguments) {
        this.arguments = arguments;
        return this;
    }
    public String getArguments() {
        return this.arguments;
    }

    public QueryPaymentBenefitClientIdResponseBody setErrorCode(String errorCode) {
        this.errorCode = errorCode;
        return this;
    }
    public String getErrorCode() {
        return this.errorCode;
    }

    public QueryPaymentBenefitClientIdResponseBody setErrorMsg(String errorMsg) {
        this.errorMsg = errorMsg;
        return this;
    }
    public String getErrorMsg() {
        return this.errorMsg;
    }

    public QueryPaymentBenefitClientIdResponseBody setResult(QueryPaymentBenefitClientIdResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public QueryPaymentBenefitClientIdResponseBodyResult getResult() {
        return this.result;
    }

    public QueryPaymentBenefitClientIdResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class QueryPaymentBenefitClientIdResponseBodyResult extends TeaModel {
        @NameInMap("companyEnableCount")
        public Long companyEnableCount;

        @NameInMap("companyPayEnableCount")
        public Long companyPayEnableCount;

        @NameInMap("companyPayUsedCount")
        public Long companyPayUsedCount;

        @NameInMap("companyUsedCount")
        public Long companyUsedCount;

        @NameInMap("personEnableCount")
        public Long personEnableCount;

        @NameInMap("personUsedCount")
        public Long personUsedCount;

        @NameInMap("personalPayEnableCount")
        public Long personalPayEnableCount;

        @NameInMap("personalPayUsedCount")
        public Long personalPayUsedCount;

        public static QueryPaymentBenefitClientIdResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            QueryPaymentBenefitClientIdResponseBodyResult self = new QueryPaymentBenefitClientIdResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setCompanyEnableCount(Long companyEnableCount) {
            this.companyEnableCount = companyEnableCount;
            return this;
        }
        public Long getCompanyEnableCount() {
            return this.companyEnableCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setCompanyPayEnableCount(Long companyPayEnableCount) {
            this.companyPayEnableCount = companyPayEnableCount;
            return this;
        }
        public Long getCompanyPayEnableCount() {
            return this.companyPayEnableCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setCompanyPayUsedCount(Long companyPayUsedCount) {
            this.companyPayUsedCount = companyPayUsedCount;
            return this;
        }
        public Long getCompanyPayUsedCount() {
            return this.companyPayUsedCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setCompanyUsedCount(Long companyUsedCount) {
            this.companyUsedCount = companyUsedCount;
            return this;
        }
        public Long getCompanyUsedCount() {
            return this.companyUsedCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setPersonEnableCount(Long personEnableCount) {
            this.personEnableCount = personEnableCount;
            return this;
        }
        public Long getPersonEnableCount() {
            return this.personEnableCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setPersonUsedCount(Long personUsedCount) {
            this.personUsedCount = personUsedCount;
            return this;
        }
        public Long getPersonUsedCount() {
            return this.personUsedCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setPersonalPayEnableCount(Long personalPayEnableCount) {
            this.personalPayEnableCount = personalPayEnableCount;
            return this;
        }
        public Long getPersonalPayEnableCount() {
            return this.personalPayEnableCount;
        }

        public QueryPaymentBenefitClientIdResponseBodyResult setPersonalPayUsedCount(Long personalPayUsedCount) {
            this.personalPayUsedCount = personalPayUsedCount;
            return this;
        }
        public Long getPersonalPayUsedCount() {
            return this.personalPayUsedCount;
        }

    }

}
