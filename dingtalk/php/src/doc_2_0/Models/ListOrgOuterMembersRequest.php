<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdoc_2_0\Models;

use AlibabaCloud\Tea\Model;

class ListOrgOuterMembersRequest extends Model
{
    /**
     * @var string[]
     */
    public $dentryUuids;

    /**
     * @var int
     */
    public $maxResults;

    /**
     * @var string[]
     */
    public $memberTypes;

    /**
     * @var string
     */
    public $nextToken;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $operatorId;
    protected $_name = [
        'dentryUuids' => 'dentryUuids',
        'maxResults' => 'maxResults',
        'memberTypes' => 'memberTypes',
        'nextToken' => 'nextToken',
        'operatorId' => 'operatorId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->dentryUuids) {
            $res['dentryUuids'] = $this->dentryUuids;
        }
        if (null !== $this->maxResults) {
            $res['maxResults'] = $this->maxResults;
        }
        if (null !== $this->memberTypes) {
            $res['memberTypes'] = $this->memberTypes;
        }
        if (null !== $this->nextToken) {
            $res['nextToken'] = $this->nextToken;
        }
        if (null !== $this->operatorId) {
            $res['operatorId'] = $this->operatorId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return ListOrgOuterMembersRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['dentryUuids'])) {
            if (!empty($map['dentryUuids'])) {
                $model->dentryUuids = $map['dentryUuids'];
            }
        }
        if (isset($map['maxResults'])) {
            $model->maxResults = $map['maxResults'];
        }
        if (isset($map['memberTypes'])) {
            if (!empty($map['memberTypes'])) {
                $model->memberTypes = $map['memberTypes'];
            }
        }
        if (isset($map['nextToken'])) {
            $model->nextToken = $map['nextToken'];
        }
        if (isset($map['operatorId'])) {
            $model->operatorId = $map['operatorId'];
        }

        return $model;
    }
}
