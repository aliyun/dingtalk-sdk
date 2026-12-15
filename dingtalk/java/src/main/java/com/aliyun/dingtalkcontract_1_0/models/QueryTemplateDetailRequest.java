// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class QueryTemplateDetailRequest extends TeaModel {
    /**
     * <p>企业ID（非必填，未传时从系统参数 orgId 转换获取）</p>
     */
    @NameInMap("corpId")
    public String corpId;

    /**
     * <p>请求ID（非必填，用于链路追踪。未传时由服务端自动生成）</p>
     */
    @NameInMap("requestId")
    public String requestId;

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

    public static QueryTemplateDetailRequest build(java.util.Map<String, ?> map) throws Exception {
        QueryTemplateDetailRequest self = new QueryTemplateDetailRequest();
        return TeaModel.build(map, self);
    }

    public QueryTemplateDetailRequest setCorpId(String corpId) {
        this.corpId = corpId;
        return this;
    }
    public String getCorpId() {
        return this.corpId;
    }

    public QueryTemplateDetailRequest setRequestId(String requestId) {
        this.requestId = requestId;
        return this;
    }
    public String getRequestId() {
        return this.requestId;
    }

    public QueryTemplateDetailRequest setTemplateId(String templateId) {
        this.templateId = templateId;
        return this;
    }
    public String getTemplateId() {
        return this.templateId;
    }

    public QueryTemplateDetailRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

}
