// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetMinuteHistoryListShrinkRequest extends TeaModel {
    @NameInMap("bizTypes")
    public String bizTypesShrink;

    @NameInMap("endTime")
    public Long endTime;

    @NameInMap("maxResults")
    public Integer maxResults;

    @NameInMap("nextToken")
    public String nextToken;

    @NameInMap("order")
    public Integer order;

    @NameInMap("scene")
    public String scene;

    @NameInMap("startTime")
    public Long startTime;

    @NameInMap("transcribeStatus")
    public Integer transcribeStatus;

    @NameInMap("unionIds")
    public String unionIdsShrink;

    public static GetMinuteHistoryListShrinkRequest build(java.util.Map<String, ?> map) throws Exception {
        GetMinuteHistoryListShrinkRequest self = new GetMinuteHistoryListShrinkRequest();
        return TeaModel.build(map, self);
    }

    public GetMinuteHistoryListShrinkRequest setBizTypesShrink(String bizTypesShrink) {
        this.bizTypesShrink = bizTypesShrink;
        return this;
    }
    public String getBizTypesShrink() {
        return this.bizTypesShrink;
    }

    public GetMinuteHistoryListShrinkRequest setEndTime(Long endTime) {
        this.endTime = endTime;
        return this;
    }
    public Long getEndTime() {
        return this.endTime;
    }

    public GetMinuteHistoryListShrinkRequest setMaxResults(Integer maxResults) {
        this.maxResults = maxResults;
        return this;
    }
    public Integer getMaxResults() {
        return this.maxResults;
    }

    public GetMinuteHistoryListShrinkRequest setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public GetMinuteHistoryListShrinkRequest setOrder(Integer order) {
        this.order = order;
        return this;
    }
    public Integer getOrder() {
        return this.order;
    }

    public GetMinuteHistoryListShrinkRequest setScene(String scene) {
        this.scene = scene;
        return this;
    }
    public String getScene() {
        return this.scene;
    }

    public GetMinuteHistoryListShrinkRequest setStartTime(Long startTime) {
        this.startTime = startTime;
        return this;
    }
    public Long getStartTime() {
        return this.startTime;
    }

    public GetMinuteHistoryListShrinkRequest setTranscribeStatus(Integer transcribeStatus) {
        this.transcribeStatus = transcribeStatus;
        return this;
    }
    public Integer getTranscribeStatus() {
        return this.transcribeStatus;
    }

    public GetMinuteHistoryListShrinkRequest setUnionIdsShrink(String unionIdsShrink) {
        this.unionIdsShrink = unionIdsShrink;
        return this;
    }
    public String getUnionIdsShrink() {
        return this.unionIdsShrink;
    }

}
